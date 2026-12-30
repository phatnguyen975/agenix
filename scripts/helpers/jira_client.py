"""Jira Cloud transport. Credentials never enter operation arguments or results."""

import base64
import json
import time
from http.client import HTTPException
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import HTTPRedirectHandler, Request, build_opener

from .core import MAX_BYTES, Record, Unavailable, decode, mapping, match, require, rows
from .workspace import credentials
from .yaml_io import load


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(
        self, req: Request, fp: Any, code: int, msg: str, headers: Any, newurl: str
    ) -> None:
        return None


def request(
    url: str,
    method: str = "GET",
    data: Record | None = None,
    auth: str = "",
    *,
    safe: bool = True,
) -> Any:
    headers = {"Accept": "application/json", "Content-Type": "application/json"}
    if auth:
        headers["Authorization"] = auth
    body = json.dumps(data).encode() if data is not None else None
    req = Request(url, data=body, headers=headers, method=method)
    for attempt in range(3):
        try:
            with build_opener(NoRedirect).open(req, timeout=20) as response:
                require(response.geturl() == url, "Unexpected redirect")
                raw = response.read(MAX_BYTES + 1)
                if len(raw) > MAX_BYTES:
                    raise Unavailable("Oversized Jira response")
                return decode(raw) if raw else {}
        except HTTPError as exc:
            delay = exc.headers.get("Retry-After", str(2**attempt))
            exc.close()
            if (
                safe
                and attempt < 2
                and exc.code in {429, 502, 503, 504}
                and delay.isdecimal()
                and int(delay) <= 10
            ):
                time.sleep(int(delay))
                continue
            raise Unavailable(f"Jira HTTP {exc.code}") from None
        except (URLError, OSError, HTTPException):
            raise Unavailable("Jira network failure") from None
    raise Unavailable("Jira unavailable")


class Client:
    def __init__(self, root: Path, site: str, cloud: str, project: str):
        self.site = match(r"https://[a-z0-9][a-z0-9-]*\.atlassian\.net", site, "site")
        self.project = match(r"[A-Z][A-Z0-9_]{1,30}", project, "project key")
        match(r"[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}", cloud, "cloud ID")
        tenant = mapping(request(site + "/_edge/tenant_info"))
        require(tenant.get("cloudId") == cloud, "Cloud ID mismatch")
        self.base = f"https://api.atlassian.com/ex/jira/{cloud}/rest/api/3/"
        info = load(credentials(root).read_bytes())
        require(set(info) == {"email", "api-token"}, "Unexpected credential fields")
        email = match(r"[^\s:@]+@[^\s:@]+", info["email"], "account")
        token = match(r"[!-~]+", info["api-token"], "token")
        self._auth = "Basic " + base64.b64encode(f"{email}:{token}".encode()).decode()
        self._private = (email, token, self._auth.removeprefix("Basic "))

    def call(
        self, path: str, method: str = "GET", data: Record | None = None, **params: Any
    ) -> Any:
        match(r"[a-zA-Z0-9_-]+(?:/[a-zA-Z0-9_-]+)*", path, "endpoint")
        url = self.base + path + ("?" + urlencode(params) if params else "")
        result = request(
            url, method, data, self._auth, safe=method == "GET" or path == "search/jql"
        )
        return self._filtered(result)

    def _filtered(self, value: Any) -> Any:
        if isinstance(value, dict):
            return {
                k: self._filtered(v)
                for k, v in value.items()
                if k.casefold() not in {"emailaddress", "authorization", "api-token"}
            }
        if isinstance(value, list):
            return [self._filtered(v) for v in value]
        if isinstance(value, str):
            for secret in self._private:
                value = value.replace(secret, "[redacted]")
        return value

    def pages(self, path: str, field: str, **params: Any) -> list[Record]:
        items: list[Record] = []
        for _ in range(100):
            page = mapping(self.call(path, startAt=len(items), maxResults=50, **params))
            require(page.get("startAt", len(items)) == len(items), "Unexpected page offset")
            batch = rows(page.get(field), field)
            items.extend(batch)
            if "total" in page:
                require(len(items) <= page["total"], "Excess page results")
                if "isLast" in page:
                    require(
                        page["isLast"] == (len(items) == page["total"]),
                        "Inconsistent pagination",
                    )
            if page.get("isLast") is True or len(items) == page.get("total"):
                return items
            require(batch, "Incomplete pagination")
        raise Unavailable("Jira page limit reached")

    def search(self, parent: str | None = None) -> list[Record]:
        body: Record = {
            "jql": f'project = "{self.project}"',
            "fields": FIELDS.split(","),
            "maxResults": 50,
        }
        if parent:
            match(self.project + r"-[1-9][0-9]*", parent, "parent")
            body["jql"] += f' AND parent = "{parent}"'
        seen: set[str] = set()
        items: list[Record] = []
        for _ in range(100):
            page = mapping(self.call("search/jql", "POST", body))
            items.extend(rows(page.get("issues")))
            token = page.get("nextPageToken")
            if not token:
                require(page.get("isLast") is not False, "Missing pagination token")
                return items
            require(
                isinstance(token, str) and token not in seen,
                "Repeated pagination token",
            )
            seen.add(token)
            body["nextPageToken"] = token
        raise Unavailable("Jira search page limit reached")


FIELDS = "summary,issuetype,project,assignee,status,parent,issuelinks,description"
