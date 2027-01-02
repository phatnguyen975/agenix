from unittest.mock import Mock

from helpers.core import Invalid, Record
from helpers.evidence import Assessment, native_repair, publication, verify_jobs
from helpers.records import ENVIRONMENT, SETTINGS, Records
from helpers.tracking import adf, parse_remote_metadata, plain

from .test_records import (
    FEATURE_FILE,
    TICKET_FILE,
    RecordsCase,
    make_environment,
    make_settings,
)


class EvidenceTests(RecordsCase):
    def test_read_only(self) -> None:
        self.commit()
        before = self.git("status", "--porcelain")
        self.assertIn('"ready": true', self.cli("verify-status.py", "F001-T01"))
        self.assertIn('"verified": false', self.cli("verify-status.py", "F001-T01-01"))
        evidence_file = self.write(".agenix/scratch/evidence.json", "{}")
        self.assertIn(
            '"ready": true',
            self.cli(
                "verify-status.py",
                "F001-T01",
                "--evidence",
                "--input",
                str(evidence_file),
            ),
        )
        self.cli("verify-status.py", "F001-T01", "--input", str(evidence_file), expect=1)
        evidence_file.unlink()
        self.cli("verify-status.py", "F999", expect=1)
        self.cli("verify-status.py", "F001", "--repository", "unrelated/demo", expect=1)
        self.assertEqual(self.git("status", "--porcelain"), before)

    def test_declared_success_insufficient(self) -> None:
        self.task.update(status="done")
        self.ticket.update(status="done")
        self.feature.update(status="done")
        self.save()
        records = Records(self.root)
        records.validate()
        records.items["F002"] = {
            "id": "F002",
            "status": "ready",
            "depends-on": ["F001"],
        }
        assessment = Assessment(records, {})
        self.assertFalse(assessment.assess("F002")["ready"])
        self.assertFalse(assessment.assess("F001")["verified"])
        self.assertEqual(assessment.assess("F001")["declared"], "done")
        self.assertIn("GitHub evidence required", assessment.assess("F001")["blockers"])

    def test_required_jobs(self) -> None:
        gh = Mock()
        job = {
            "name": "tests",
            "head_sha": "a" * 40,
            "status": "completed",
            "conclusion": "success",
        }
        for override in (
            {"conclusion": "failure"},
            {"conclusion": "skipped"},
            {"status": "pending"},
            {"head_sha": "b" * 40},
            {"name": "wrong"},
        ):
            gh.api.return_value = {
                "check_runs": [{**job, **override}],
                "total_count": 1,
            }
            with self.assertRaises(Invalid):
                verify_jobs(gh, "a" * 40, ["tests"])
        gh.api.return_value = {"check_runs": [job, job], "total_count": 2}
        with self.assertRaises(Invalid):
            verify_jobs(gh, "a" * 40, ["tests"])
        gh.api.side_effect = [
            {"check_runs": [job], "total_count": 2},
            {"check_runs": [{**job, "name": "lint"}], "total_count": 2},
        ]
        verify_jobs(gh, "a" * 40, ["lint", "tests"])

    def test_local_delivery(self) -> None:
        self.feature["status"] = self.ticket["status"] = self.task["status"] = "done"
        self.save()
        self.git("add", "--all")
        self.git("commit", "-qm", "Implement F001-T01 F001-T01-01")
        head = self.git("rev-parse", "HEAD")
        gh = Mock(root=self.root, repo="example/demo")
        gh.check.return_value = {"branch": "main"}
        pr: Record = {
            "base": {"ref": "main", "repo": {"full_name": "example/demo"}},
            "head": {"sha": head, "repo": {"full_name": "example/demo"}},
            "merged": True,
            "merge_commit_sha": head,
        }
        job = {
            "name": "Application Gate",
            "head_sha": head,
            "status": "completed",
            "conclusion": "success",
        }

        def remote(path: str) -> Record:
            if path.startswith("commits/"):
                return {"check_runs": [job], "total_count": 1}
            if path.startswith("branches/"):
                return {"commit": {"sha": head}}
            return pr

        gh.api.side_effect = remote
        decision = {
            "id": "8",
            "author": "approver",
            "body": f"Approved F001 F001-T01 at {head}",
        }
        gh.comments.return_value = [decision]
        proof = {
            "head": head,
            "integration": head,
            "pr": "12",
            "decision": decision,
            "checks": ["Application Gate"],
            "post-checks": ["Application Gate"],
        }
        proofs = {
            "F001": proof,
            "F001-T01": proof,
            "F001-T01-01": {
                "commit": head,
                "head": head,
            },
        }
        records = Records(self.root)
        records.validate()
        result = Assessment(records, proofs, gh).assess("F001")
        self.assertTrue(result["verified"], result)
        for change in (
            {"head": "b" * 40},
            {"pr": 1},
            {"post-checks": ["absent"]},
            {"decision": {**decision, "author": "other"}},
        ):
            with self.assertRaises(Invalid):
                publication(gh, self.feature, {**proof, **change})
        pr["merged"] = False
        self.assertFalse(Assessment(records, proofs, gh).assess("F001")["verified"])

    def test_operation_evidence(self) -> None:
        env = make_environment()
        del env["operations"][-1]["ci-jobs"]
        self.write(ENVIRONMENT, env)
        self.git("add", "--all")
        self.git("commit", "-qm", "Implement F001-T01-01")
        head = self.git("rev-parse", "HEAD")
        gh = Mock(root=self.root)
        proof: Record = {"commit": head, "head": head}
        with self.assertRaises(Invalid):
            publication(gh, self.task, proof)
        result = {
            "revision": head,
            "check": "unit",
            "verdict": "pass",
            "observed": "Passed",
        }
        self.task["results"] = [result]
        publication(gh, self.task, proof)
        for change in ({"revision": "f" * 40}, {"verdict": "fail"}):
            self.task["results"] = [result, {**result, **change}]
            with self.assertRaises(Invalid):
                publication(gh, self.task, proof)
        gh.api.assert_not_called()

    def test_repair_delivery(self) -> None:
        self.feature["status"] = self.ticket["status"] = self.task["status"] = "done"
        self.save()
        self.git("add", "--all")
        self.git("commit", "-qm", "Implement F001-T01-01")
        old = self.git("rev-parse", "HEAD")
        path = TICKET_FILE.replace("T01", "T02")
        repair: Record = {
            **self.ticket,
            "id": "F001-T02",
            "status": "ready",
            "type": "fix",
        }
        del repair["tasks"]
        self.feature["tickets"].append({"id": repair["id"], "path": path})
        self.write(path, repair)
        self.save()
        with self.assertRaises(Invalid):
            Records(self.root, baseline=old).validate()
        link: Record = {"id": repair["id"], "revision": old, "failed-jobs": ["Smoke"]}
        repair["references"] = [
            {
                "source": "https://example.com/runs/123",
                "focus": f"Repair F001-T01 at {old}",
            }
        ]
        self.write(path, repair)
        records = Records(self.root, baseline=old)
        records.validate()
        self.assertFalse(Assessment(records, {}).assess("F001")["verified"])
        selected = Records(self.root, scope="F001-T01")
        selected.validate(selected_only=True)
        self.assertNotIn("F001-T02", selected.items)
        for change in ({"depends-on": ["F001-T01"]}, {"type": "feature"}):
            self.write(path, {**repair, **change})
            with self.assertRaises(Invalid):
                Records(self.root, baseline=old).validate()
        repair.update(status="done", tasks=[{**self.task, "id": "F001-T02-01"}])
        self.write(path, repair)
        self.git("add", "--all")
        self.git("commit", "-qm", "Repair F001-T02-01")
        new = self.git("rev-parse", "HEAD")
        records = Records(self.root, baseline=old)
        records.validate()
        gh = Mock(root=self.root, repo="example/demo")
        gh.check.return_value = {"branch": "main"}
        outcomes = {old: "failure", new: "success"}

        def remote(path: str) -> Record:
            if path.startswith("branches/"):
                return {"commit": {"sha": new}}
            if path.startswith("commits/"):
                sha = path.split("/")[1]
                job = {"head_sha": sha, "status": "completed"}
                return {
                    "total_count": 2,
                    "check_runs": [
                        {**job, "name": "Application Gate", "conclusion": "success"},
                        {**job, "name": "Smoke", "conclusion": outcomes[sha]},
                    ],
                }
            sha = old if path == "pulls/1" else new
            repo = {"full_name": gh.repo}
            return {
                "head": {"sha": sha, "repo": repo},
                "base": {"ref": "main", "repo": repo},
                "merged": True,
                "merge_commit_sha": sha,
            }

        gh.api.side_effect = remote
        proofs: Record = {}
        comments: list[Record] = []
        for number, sha in (("1", old), ("2", new)):
            key = "F001-T0" + number
            decision = {
                "id": number,
                "author": "owner",
                "body": f"Approved F001 {key} at {sha}",
            }
            comments.append(decision)
            proofs[key] = {
                "pr": number,
                "integration": sha,
                "head": sha,
                "checks": ["Application Gate"],
                "post-checks": ["Smoke"],
                "decision": decision,
            }
            proofs[key + "-01"] = {
                "commit": sha,
                "head": sha,
                "pr": number,
            }
        gh.comments.return_value = comments
        proofs["F001"] = proofs["F001-T02"]
        self.assertFalse(Assessment(records, proofs, gh).assess("F001-T01")["verified"])
        for change in (
            {"revision": new},
            {"id": "F001-T01"},
            {"failed-jobs": ["unrelated"]},
            {"failed-jobs": []},
        ):
            proofs["F001-T01"]["repair"] = {**link, **change}
            self.assertFalse(Assessment(records, proofs, gh).assess("F001-T01")["verified"])
        proofs["F001-T01"]["repair"] = link
        selected = Records(self.root, scope="F001-T01")
        selected.validate(selected_only=True)
        self.assertTrue(Assessment(selected, proofs, gh).assess("F001-T01")["verified"])
        assessment = Assessment(records, proofs, gh)
        self.assertTrue(assessment.assess("F001-T01")["verified"], assessment.assess("F001-T01"))
        self.assertTrue(assessment.assess("F001")["verified"])
        for sha, invalid in ((old, "success"), (new, "failure"), (old, "skipped")):
            previous = outcomes[sha]
            outcomes[sha] = invalid
            self.assertFalse(Assessment(records, proofs, gh).assess("F001-T01")["verified"])
            outcomes[sha] = previous
        multi_link: Record = {
            "id": repair["id"],
            "revision": old,
            "failed-jobs": ["Smoke", "Integration"],
        }
        proofs["F001-T01"]["post-checks"] = ["Smoke", "Integration"]
        proofs["F001-T01"]["repair"] = multi_link
        proofs["F001-T02"]["post-checks"] = ["Smoke", "Integration"]
        old_remote = gh.api.side_effect

        def multi_remote(path: str) -> Record:
            data = old_remote(path)
            if path.startswith("commits/"):
                sha = path.split("/")[1]
                data["check_runs"].append(
                    {
                        "head_sha": sha,
                        "status": "completed",
                        "name": "Integration",
                        "conclusion": outcomes[sha],
                    }
                )
                data["total_count"] = len(data["check_runs"])
            return data

        gh.api.side_effect = multi_remote
        self.assertTrue(Assessment(records, proofs, gh).assess("F001-T01")["verified"])

    def test_remote_repair_reference(self) -> None:
        revision = "a" * 40
        row = f"https://example.com/run | Repair F001-T01 at {revision} | Failure"
        md_link = f"[Run 123](https://example.com/run) | Repair F001-T01 at {revision} | Failure"
        for description in (row, f"| {row} |", f"| {md_link} |"):
            self.assertEqual(native_repair(description), ("F001-T01", revision))
        self.assertIsNone(native_repair("Unrelated " + revision))
        for invalid in (row.replace("https:", "http:"), row + "\n" + row):
            with self.assertRaises(Invalid):
                native_repair(invalid)

    def test_remote_unconfirmed(self) -> None:
        (self.root / TICKET_FILE).unlink()
        (self.root / TICKET_FILE).parent.rmdir()
        self.write(SETTINGS, make_settings("github"))
        self.feature["tickets"] = [
            {
                "id": "F001-T01",
                "key": "42",
                "url": "https://github.com/example/demo/issues/42",
            }
        ]
        self.write(FEATURE_FILE, self.feature)
        records = Records(self.root)
        records.validate()
        tracker = Mock()
        tracker.prerequisites.return_value = set()
        tracker.get.return_value = {"item": "F002-T01", "status": "done"}
        report = Assessment(records, {}, Mock(), tracker).assess("F001-T01")
        self.assertFalse(report["verified"])
        self.assertIsNone(report["ready"])
        tracker.get.return_value = {
            "item": "F001-T01",
            "status": "done",
            "url": "https://github.com/example/demo/issues/42",
            "description": "- **Covers:** AC-01\n\n## Dependencies\n\nNone\n",
        }
        tracker.children.return_value = []
        report = Assessment(records, {"F001-T01": {"tasks": [self.task]}}, Mock(), tracker).assess(
            "F001-T01"
        )
        self.assertIn("Incomplete child mapping", report["blockers"])

    def test_remote_task_plan(self) -> None:
        (self.root / TICKET_FILE).unlink()
        (self.root / TICKET_FILE).parent.rmdir()
        self.write(SETTINGS, make_settings("github"))
        self.feature["tickets"] = [
            {
                "id": "F001-T01",
                "key": "42",
                "url": "https://github.com/example/demo/issues/42",
            }
        ]
        self.write(FEATURE_FILE, self.feature)
        records = Records(self.root)
        records.validate()
        native = {
            "key": "43",
            "parent": "42",
            "url": "https://github.com/example/demo/issues/43",
            "item": self.task["id"],
            "status": "ready",
        }
        tracker = Mock()
        tracker.get.return_value = native
        tracker.prerequisites.return_value = set()
        tracker.children.return_value = [native]
        plan = {
            "id": "5",
            "author": "owner",
            "body": f"Approved {self.task['id']} {native['url']}",
        }
        tracker.comments.return_value = [plan]
        proof = {"F001-T01": {"plan": plan, "tasks": [{**self.task, "key": "43"}]}}
        result = Assessment(records, proof, Mock(), tracker).assess(self.task["id"])
        self.assertEqual(result["declared"], "ready", result)
        self.assertTrue(result["ready"])
        records.items.pop(self.task["id"])
        native["status"] = None
        result = Assessment(records, proof, Mock(), tracker).assess(self.task["id"])
        self.assertIsNone(result["declared"])
        self.assertTrue(result["ready"])
        self.assertFalse(result["verified"])
        records.items.pop(self.task["id"])
        tracker.comments.return_value = [{**plan, "author": "other"}]
        self.assertIsNone(
            Assessment(records, proof, Mock(), tracker).assess(self.task["id"])["ready"]
        )

    def test_remote_delivery_and_manual_task(self) -> None:
        (self.root / TICKET_FILE).unlink()
        (self.root / TICKET_FILE).parent.rmdir()
        self.write(SETTINGS, make_settings("github"))
        self.feature["status"] = "done"
        self.feature["tickets"] = [
            {
                "id": "F001-T01",
                "key": "42",
                "url": "https://github.com/example/demo/issues/42",
            }
        ]
        self.write(FEATURE_FILE, self.feature)
        self.git("add", "--all")
        self.git("commit", "-qm", "Ship F001 F001-T01 F001-T01-01")
        head = self.git("rev-parse", "HEAD")
        manual_task: Record = {
            **self.task,
            "verification": {
                "method": "manual",
                "level": "e2e",
                "environment": "web / desktop",
                "checks": [],
                "procedure": "Confirm search UX with reviewer.",
            },
        }
        gh = Mock(root=self.root, repo="example/demo")
        gh.check.return_value = {"branch": "main"}
        pr: Record = {
            "base": {"ref": "main", "repo": {"full_name": "example/demo"}},
            "head": {"sha": head, "repo": {"full_name": "example/demo"}},
            "merged": True,
            "merge_commit_sha": head,
        }
        job = {
            "name": "ci",
            "head_sha": head,
            "status": "completed",
            "conclusion": "success",
        }

        def remote(path: str) -> Record:
            if path.startswith("commits/"):
                return {"check_runs": [job], "total_count": 1}
            if path.startswith("branches/"):
                return {"commit": {"sha": head}}
            return pr

        gh.api.side_effect = remote
        decision = {
            "id": "9",
            "author": "approver",
            "body": f"Approved F001 F001-T01 F001-T01-01 at {head}",
        }
        gh.comments.return_value = [decision]
        native_ticket: Record = {
            "key": "42",
            "item": "F001-T01",
            "status": "done",
            "url": "https://github.com/example/demo/issues/42",
            "description": "- **Covers:** AC-01\n\n## Dependencies\n\nNone\n",
        }
        native_task: Record = {
            "key": "43",
            "parent": "42",
            "url": "https://github.com/example/demo/issues/43",
            "item": "F001-T01-01",
            "status": "done",
        }
        plan = {
            "id": "5",
            "author": "owner",
            "body": f"Approved F001-T01-01 {native_task['url']}",
        }
        tracker = Mock()
        tracker.get.side_effect = lambda key: native_ticket if key == "42" else native_task
        tracker.prerequisites.return_value = set()
        tracker.children.return_value = [native_task]
        tracker.comments.return_value = [plan]
        proof = {
            "head": head,
            "integration": head,
            "pr": "12",
            "decision": decision,
            "checks": ["ci"],
            "post-checks": ["ci"],
        }
        proofs = {
            "F001": proof,
            "F001-T01": {
                **proof,
                "plan": plan,
                "tasks": [{**manual_task, "key": "43"}],
            },
            "F001-T01-01": {
                "commit": head,
                "head": head,
                "pr": "12",
                "decision": decision,
            },
        }
        records = Records(self.root)
        records.validate()
        result = Assessment(records, proofs, gh, tracker).assess("F001")
        self.assertTrue(result["verified"], result)
        no_commit_proofs = {
            **proofs,
            "F001-T01-01": {"head": head, "pr": "12", "decision": decision},
        }
        gh.api.reset_mock()
        result_no_commit = Assessment(records, no_commit_proofs, gh, tracker).assess("F001")
        self.assertTrue(result_no_commit["verified"], result_no_commit)
        pull_calls = [c for c in gh.api.call_args_list if c.args == ("pulls/12",)]
        self.assertEqual(len(pull_calls), 1)
        bad_proofs = {**no_commit_proofs, "F001-T01-01": {"head": head, "pr": "12"}}
        failed_child = Assessment(records, bad_proofs, gh, tracker).assess("F001-T01")
        self.assertFalse(failed_child["verified"])
        self.assertTrue(
            any("Child F001-T01-01 unverified:" in b for b in failed_child["blockers"]),
            failed_child["blockers"],
        )

    def test_remote_canceled_sibling_and_cancellation_proof(self) -> None:
        (self.root / TICKET_FILE).unlink()
        (self.root / TICKET_FILE).parent.rmdir()
        self.write(SETTINGS, make_settings("github"))
        self.feature["status"] = "in-progress"
        self.feature["tickets"] = [
            {
                "id": "F001-T01",
                "key": "42",
                "url": "https://github.com/example/demo/issues/42",
            }
        ]
        self.write(FEATURE_FILE, self.feature)
        self.git("add", "--all")
        self.git("commit", "-qm", "Implement F001-T01 F001-T01-01")
        head = self.git("rev-parse", "HEAD")
        gh = Mock(root=self.root, repo="example/demo")
        gh.check.return_value = {"branch": "main"}
        pr: Record = {
            "base": {"ref": "main", "repo": {"full_name": "example/demo"}},
            "head": {"sha": head, "repo": {"full_name": "example/demo"}},
            "merged": True,
            "merge_commit_sha": head,
        }
        job = {
            "name": "Application Gate",
            "head_sha": head,
            "status": "completed",
            "conclusion": "success",
        }

        def remote(path: str) -> Record:
            if path.startswith("commits/"):
                return {"check_runs": [job], "total_count": 1}
            if path.startswith("branches/"):
                return {"commit": {"sha": head}}
            return pr

        gh.api.side_effect = remote
        decision = {
            "id": "9",
            "author": "approver",
            "body": f"Approved F001-T01 at {head}",
        }
        gh.comments.return_value = [decision]
        native_ticket: Record = {
            "key": "42",
            "item": "F001-T01",
            "status": "done",
            "url": "https://github.com/example/demo/issues/42",
            "description": "- **Covers:** AC-01\n\n## Dependencies\n\nNone\n",
        }
        native_task1: Record = {
            "key": "43",
            "parent": "42",
            "url": "https://github.com/example/demo/issues/43",
            "item": "F001-T01-01",
            "status": "done",
        }
        native_task2: Record = {
            "key": "44",
            "parent": "42",
            "url": "https://github.com/example/demo/issues/44",
            "item": "F001-T01-02",
            "status": "canceled",
        }
        plan = {
            "id": "5",
            "author": "owner",
            "body": (
                f"Approved F001-T01-01 {native_task1['url']} and F001-T01-02 {native_task2['url']}"
            ),
        }
        by_key = {"42": native_ticket, "43": native_task1, "44": native_task2}
        tracker = Mock()
        tracker.get.side_effect = lambda key: by_key[key]
        tracker.prerequisites.return_value = set()
        tracker.children.return_value = [native_task1, native_task2]
        tracker.comments.return_value = [plan]
        task2: Record = {
            **self.task,
            "id": "F001-T01-02",
            "title": "Superseded task",
            "status": "canceled",
            "key": "44",
        }
        base_proofs: Record = {
            "F001-T01": {
                "head": head,
                "integration": head,
                "pr": "12",
                "decision": decision,
                "checks": ["Application Gate"],
                "post-checks": ["Application Gate"],
                "plan": plan,
                "tasks": [{**self.task, "key": "43"}, task2],
            },
            "F001-T01-01": {
                "commit": head,
                "head": head,
                "pr": "12",
            },
        }
        result = {
            "revision": head,
            "check": "unit",
            "verdict": "pass",
            "observed": "All tests passed",
        }
        base_proofs["F001-T01"]["tasks"][0]["results"] = [result]
        records = Records(self.root)
        records.validate()
        missing_result = Assessment(records, base_proofs, gh, tracker).assess("F001-T01-01")
        self.assertIn("Unconfirmed remote task result", missing_result["blockers"])
        tracker.comments.return_value = [
            plan,
            {"id": "6", "body": f"F001-T01-01 {head} unit pass All tests passed"},
        ]
        # Sibling task1 assesses cleanly even though task2 is canceled without local cancellation
        records = Records(self.root)
        records.validate()
        r1 = Assessment(records, base_proofs, gh, tracker).assess("F001-T01-01")
        self.assertEqual(r1["declared"], "done", r1)
        self.assertTrue(r1["ready"], r1)
        self.assertTrue(r1["verified"], r1)
        # Canceled task2 reports declared=canceled instead of crashing _tasks()
        records = Records(self.root)
        records.validate()
        r2 = Assessment(records, base_proofs, gh, tracker).assess("F001-T01-02")
        self.assertEqual(r2["declared"], "canceled", r2)
        self.assertFalse(r2["verified"])
        self.assertIn("Canceled work cannot satisfy dependencies", r2["blockers"])
        # Parent ticket rejects missing cancellation decision
        records = Records(self.root)
        records.validate()
        missing = Assessment(records, base_proofs, gh, tracker).assess("F001-T01")
        self.assertFalse(missing["verified"])
        self.assertIn("Missing cancellation decision", missing["blockers"])
        # Parent ticket rejects malformed cancellation proof
        records = Records(self.root)
        records.validate()
        bad_proofs = {
            **base_proofs,
            "F001-T01-02": {"cancellation": {"reason": "incomplete"}},
        }
        malformed = Assessment(records, bad_proofs, gh, tracker).assess("F001-T01")
        self.assertFalse(malformed["verified"])
        self.assertIn("Expected list for affected items", malformed["blockers"])
        # Parent ticket rejects non-HTTPS / missing reference in remote cancellation proof
        valid_cancel = {
            "reason": "Superseded by F001-T01-01",
            "affected": [],
            "canceled-by": "reviewer",
            "canceled-at": "2026-12-30",
            "references": [{"source": "https://github.com/example/demo/issues/44#issuecomment-1"}],
        }
        records = Records(self.root)
        records.validate()
        bad_ref = {
            **base_proofs,
            "F001-T01-02": {
                "cancellation": {
                    **valid_cancel,
                    "references": [{"source": "missing.md"}],
                }
            },
        }
        self.assertFalse(Assessment(records, bad_ref, gh, tracker).assess("F001-T01")["verified"])
        # Parent ticket verifies when valid remote cancellation proof is supplied
        records = Records(self.root)
        records.validate()
        good_proofs = {**base_proofs, "F001-T01-02": {"cancellation": valid_cancel}}
        verified = Assessment(records, good_proofs, gh, tracker).assess("F001-T01")
        self.assertTrue(verified["verified"], verified)

    def test_jira_adf_links_in_plan_and_repair(self) -> None:
        old = "a" * 40
        repair_md = (
            "## Details\n\n"
            "- **Covers:** AC-01\n\n"
            "## Dependencies\n\n"
            "None\n\n"
            "## References\n\n"
            "| Source | Focus | Purpose |\n"
            "| ------ | ----- | ------- |\n"
            f"| [CI Run](https://github.com/example/demo/actions/runs/9) | Repair F001-T01 at {old} | Failure |\n"
        )
        rendered = plain(adf(repair_md))
        self.assertEqual(parse_remote_metadata(rendered, "F001-T02"), (["AC-01"], []))
        self.assertEqual(native_repair(rendered), ("F001-T01", old))
        plan_text = plain(
            adf(
                "Approved plan:\n\n"
                "- F001-T01-01 ([AGX-9](https://example.atlassian.net/browse/AGX-9))\n"
            )
        )
        self.assertIn("https://example.atlassian.net/browse/AGX-9", plan_text)
