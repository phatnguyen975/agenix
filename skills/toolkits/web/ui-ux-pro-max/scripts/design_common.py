"""Shared types, locale, color and file helpers for design generation and previews."""

from __future__ import annotations

import hashlib
import os
import re
import tempfile
import unicodedata
from pathlib import Path
from typing import TypedDict

from core import Row
from reasoning_contract import ActivatedRule

__all__ = [
    "MAX_SLUG_LENGTH",
    "SEMANTIC_COLOR_ENTRIES",
    "_CHINESE_TYPOGRAPHY",
    "Design",
    "DesignDraft",
    "PreviewResult",
    "_button_outline_text_color",
    "_chinese_script",
    "_contrast_ratio",
    "_infer_chinese_lang",
    "_palette_is_dark",
    "_relative_luminance",
    "_write_persisted_file",
    "resolve_preview_locale",
    "safe_slug",
]


class _PreviewFiles(TypedDict):
    status: str
    preview_file: str
    created_files: list[str]


class PreviewResult(_PreviewFiles, total=False):
    message: str


class DesignDraft(TypedDict, total=False):
    """Fields accepted when rendering an incomplete design."""

    project_name: str
    lang: str
    direction: str
    ui_direction: str
    category: str
    pattern: Row
    style: Row
    colors: Row
    typography: Row
    key_effects: str
    anti_patterns: str
    color_mode: str
    dials: dict[str, str | int | None]
    motion_snippet: Row
    spacing_scale: Row | None


class Design(TypedDict):
    project_name: str
    lang: str
    direction: str
    ui_direction: str
    category: str
    pattern: Row
    style: Row
    colors: Row
    typography: Row
    key_effects: str
    anti_patterns: str
    decision_rules: dict[str, list[str]]
    activated_rules: list[ActivatedRule]
    constraints: list[str]
    reasoning_default: bool
    source_identities: dict[str, str | None]
    color_mode: str
    source_derivations: dict[str, str | None]
    severity: str
    dials: dict[str, str | int | None]
    dial_conflicts: list[str]
    motion_snippet: Row
    spacing_scale: Row | None


_RTL_LANGUAGES = {"ar", "fa", "he", "ps", "ur", "yi"}

# High-frequency characters that exist in only one Chinese script. Characters
# shared by both scripts (e.g. 中, 文, 網 vs 网 aside) carry no signal and are
# ignored, so a query made only of shared characters stays plain "zh".
_HANS_CHARS = frozenset(
    "们这个网页设计数据医疗电务应开关员级东车门问间时会对说经济产业实现发动学习书语读写图标"
    + "颜体买卖货购单订预约银统视频戏乐爱导仪盘录户册码钱价报赛运农资讯号线络机构际联简为与么"
    + "从进选择项题头显状态览浏链层类别处认证权隐护账结馆饭宾剧场画风洁质专职区块历诊费广亲"
)
_HANT_ONLY_CHARS = (
    frozenset(
        "們這個網頁設計數據醫療電務應開關員級東車門問間時會對說經濟產業實現發動學習書語讀寫圖標"
        + "顏體買賣貨購單訂預約銀統視頻戲樂愛導儀盤錄戶冊碼錢價報賽運農資訊號線絡機構際聯簡為與麼"
        + "從進選擇項題頭顯狀態覽瀏鏈層類別處認證權隱護賬結館飯賓劇場畫風潔質專職區塊歷診費廣親"
    )
    - _HANS_CHARS
)
_HANS_ONLY_CHARS = _HANS_CHARS - _HANT_ONLY_CHARS
_HAN_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff]")
_KANA_HANGUL_RE = re.compile(r"[\u3040-\u30ff\uac00-\ud7af]")

# Font pairing rows in typography.csv used for each Chinese script.
_CHINESE_TYPOGRAPHY = {"hant": "Chinese Traditional", "hans": "Chinese Simplified"}


def _infer_chinese_lang(text: str):
    """Return zh-Hant, zh-Hans or zh for Chinese text, None otherwise.

    Japanese (kana) and Korean (hangul) text is left alone. When both scripts
    are equally represented, or only shared characters appear, returns "zh".
    """
    text = str(text or "")
    if not _HAN_RE.search(text) or _KANA_HANGUL_RE.search(text):
        return None
    hant = sum(1 for ch in text if ch in _HANT_ONLY_CHARS)
    hans = sum(1 for ch in text if ch in _HANS_ONLY_CHARS)
    if hant > hans:
        return "zh-Hant"
    if hans > hant:
        return "zh-Hans"
    return "zh"


def _chinese_script(lang: str | None):
    """Map a BCP 47 tag to "hant" / "hans" (None when not a scripted Chinese tag)."""
    parts = [p.lower() for p in str(lang or "").replace("_", "-").split("-") if p]
    if not parts or parts[0] != "zh":
        return None
    # In BCP 47 tags the explicit script precedes the region.
    for subtag in parts[1:]:
        if subtag in _CHINESE_TYPOGRAPHY:
            return subtag
        if subtag in {"tw", "hk", "mo"}:
            return "hant"
        if subtag in {"cn", "sg", "my"}:
            return "hans"
    return None


def resolve_preview_locale(
    text: str, lang: str | None = None, direction: str | None = None
) -> tuple[str, str]:
    """Resolve preview language and direction; only letters count for inference."""
    normalized_lang = str(lang).strip().replace("_", "-") if lang is not None else ""
    if normalized_lang:
        primary_subtag = normalized_lang.split("-")[0].lower()
        default_direction = "rtl" if primary_subtag in _RTL_LANGUAGES else "ltr"
        return normalized_lang, direction or default_direction

    for character in text:
        if not character.isalpha() or unicodedata.bidirectional(character) not in {
            "R",
            "AL",
        }:
            continue
        name = unicodedata.name(character, "")
        if name.startswith("ARABIC "):
            inferred_lang = "ar"
        elif name.startswith("HEBREW "):
            inferred_lang = "he"
        else:
            inferred_lang = "und"
        return inferred_lang, direction or "rtl"

    chinese_lang = _infer_chinese_lang(text)
    if chinese_lang:
        return chinese_lang, direction or "ltr"
    return "en", direction or "ltr"


SEMANTIC_COLOR_ENTRIES = (
    ("Primary", "primary", "--color-primary"),
    ("On Primary", "on_primary", "--color-on-primary"),
    ("Secondary", "secondary", "--color-secondary"),
    ("On Secondary", "on_secondary", "--color-on-secondary"),
    ("Accent/CTA", "accent", "--color-accent"),
    ("On Accent/CTA", "on_accent", "--color-on-accent"),
    ("Background", "background", "--color-background"),
    ("Foreground", "foreground", "--color-foreground"),
    ("Card", "card", "--color-card"),
    ("Card Foreground", "card_foreground", "--color-card-foreground"),
    ("Muted", "muted", "--color-muted"),
    ("Muted Foreground", "muted_foreground", "--color-muted-foreground"),
    ("Border", "border", "--color-border"),
    ("Destructive", "destructive", "--color-destructive"),
    ("On Destructive", "on_destructive", "--color-on-destructive"),
    ("Ring", "ring", "--color-ring"),
)

# Relative luminance below which a Background hex counts as a dark surface.
# #1F2937 (the lightest dark background in colors.csv) sits at ~0.026 and
# #E8ECF1 (the darkest light background) at ~0.79, so the gap is wide.
_DARK_BACKGROUND_MAX_LUMINANCE = 0.18


def _relative_luminance(hex_color: str | None) -> float | None:
    """WCAG relative luminance of a #RRGGBB string, or None if unparseable."""
    if not hex_color:
        return None
    value = hex_color.strip().lstrip("#")
    if len(value) == 3:
        value = "".join(c * 2 for c in value)
    if len(value) != 6:
        return None
    try:
        channels = [int(value[i : i + 2], 16) / 255 for i in (0, 2, 4)]
    except ValueError:
        return None
    linear = [
        c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels
    ]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def _palette_is_dark(palette: Row | None) -> bool:
    """True when a colors.csv row's Background is a dark surface."""
    luminance = _relative_luminance((palette or {}).get("Background", ""))
    return luminance is not None and luminance < _DARK_BACKGROUND_MAX_LUMINANCE


def _contrast_ratio(first: str, second: str) -> float | None:
    """WCAG contrast ratio for two hex colors, or None if either is invalid."""
    first_luminance = _relative_luminance(first)
    second_luminance = _relative_luminance(second)
    if first_luminance is None or second_luminance is None:
        return None
    lighter = max(first_luminance, second_luminance)
    darker = min(first_luminance, second_luminance)
    return (lighter + 0.05) / (darker + 0.05)


def _button_outline_text_color(colors: Row) -> str:
    """Primary for outline-button text when it is readable, else the foreground."""
    primary = colors.get("primary", "#2563EB")
    background = colors.get("background", "#FFFFFF")
    if (_contrast_ratio(primary, background) or 0) >= 4.5:
        return primary
    return colors.get("foreground") or primary


# Keeps persisted names far below the 255-byte file name limit and Windows'
# 260-character path limit, even with ".md" and the temp-file affixes added.
MAX_SLUG_LENGTH = 80


def safe_slug(name: object, fallback: str = "default") -> str:
    """Slugify a name into a single safe path segment.

    Only letters, digits, combining marks, '_' and '-' survive (Unicode included,
    so non-ASCII names stay distinct); every other character (including '/', '\\'
    and '.') collapses into '-'. This makes path traversal via project/page names
    (e.g. "../../etc") impossible — the slug can never leave its parent dir.

    Slugs longer than MAX_SLUG_LENGTH bytes are cut and end with a short hash of
    the full slug, so long names still map to distinct, writable paths.
    """
    name = unicodedata.normalize("NFC", str(name).lower())
    # \w drops combining marks (Devanagari, Thai, Arabic vowel signs), which would
    # merge e.g. कि and की; keep them attached to their base letter
    kept = "".join(
        c
        if c.isalnum() or c in "_-" or unicodedata.category(c).startswith("M")
        else "-"
        for c in name
    )
    slug = re.sub(r"-+", "-", kept).strip("-")
    # File name limits count bytes, and a non-ASCII character takes 2 to 4 of them
    raw = slug.encode("utf-8")
    if len(raw) > MAX_SLUG_LENGTH:
        digest = hashlib.sha1(raw).hexdigest()[:8]
        slug = f"{raw[: MAX_SLUG_LENGTH - 9].decode('utf-8', 'ignore').rstrip('-')}-{digest}"
    return slug or fallback


def _write_persisted_file(path: Path, content: str, force: bool) -> None:
    """Write fully to a temp file, then publish atomically."""
    temp_name = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=path.parent,
            prefix=f".{path.name}.",
            suffix=".tmp",
            delete=False,
        ) as handle:
            temp_name = handle.name
            _ = handle.write(content)
            handle.flush()
            os.fsync(handle.fileno())
        if force:
            os.replace(temp_name, path)
            temp_name = None
        else:
            # A same-filesystem hard link atomically publishes only if the
            # destination is absent. Losing writers get FileExistsError.
            os.link(temp_name, path)
    finally:
        if temp_name and os.path.exists(temp_name):
            os.unlink(temp_name)
