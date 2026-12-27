"""Exercise the HTML scanner through its public CLI."""

import subprocess
import sys
import tempfile
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parent.parent / "html-token-validator.py"


def _errors(html: str) -> list[str]:
    with tempfile.TemporaryDirectory() as tmp:
        page = Path(tmp) / "example.html"
        _ = page.write_text(html, encoding="utf-8")
        result = subprocess.run(
            [sys.executable, str(SCRIPT), str(page)],
            capture_output=True,
            encoding="utf-8",
            check=False,
        )
    errors = [
        line.removeprefix(f"{page}: ")
        for line in result.stdout.splitlines()
        if line.startswith(f"{page}: ")
    ]
    assert result.returncode == int(bool(errors)), result.stderr
    assert "HTML design token scan: files=1" in result.stdout
    return errors


@pytest.mark.parametrize("font", ["Inter", "Lato", "Raleway", "Merriweather", "Barlow"])
@pytest.mark.parametrize("quote", ["'", '"'])
def test_hardcoded_font_is_flagged(font: str, quote: str) -> None:
    html = f"<style>body {{ font-family: {quote}{font}{quote}, sans-serif; }}</style>"
    errors = _errors(html)
    assert any("Hardcoded font" in e for e in errors)


def _font_errors(css: str) -> list[str]:
    html = f"<style>{css}</style>"
    errors = _errors(html)
    return [e for e in errors if "Hardcoded font" in e]


@pytest.mark.parametrize(
    "declaration",
    [
        "font-family: 'Space Grotesk';",
        'font-family: "Inter";',
        "font-family: Inter, sans-serif;",
        "font-family: Georgia;",
        pytest.param(
            "font-family:\n    'Inter',\n    sans-serif;", id="next-line-stack"
        ),
    ],
)
def test_font_family_without_a_token_is_flagged(declaration: str) -> None:
    assert _font_errors(f"h1 {{ {declaration} }}")


def test_font_family_in_an_inline_style_is_flagged() -> None:
    html = "<h1 style=\"font-family: 'Space Grotesk'\">Title</h1>"
    errors = _errors(html)
    assert any("Hardcoded font in inline style" in e for e in errors)


@pytest.mark.parametrize(
    "declaration",
    [
        "font-family: var(--typography-font-heading);",
        "font-family:var(--typography-font-body), sans-serif;",
        "font-family: inherit;",
    ],
)
def test_font_family_from_a_token_or_keyword_passes(declaration: str) -> None:
    assert _font_errors(f"h1 {{ {declaration} }}") == []


def test_font_face_rule_may_name_its_family() -> None:
    face = "@font-face { font-family: 'Space Grotesk'; src: url(sg.woff2); }"
    assert (
        _font_errors(face + " h1 { font-family: var(--typography-font-heading); }")
        == []
    )
    # Only the @font-face block is exempt, not the rules after it.
    assert len(_font_errors(face + " h1 { font-family: 'Space Grotesk'; }")) == 1


def _hex_errors(body: str) -> list[str]:
    html = body
    errors = _errors(html)
    return [e for e in errors if "hex color" in e]


@pytest.mark.parametrize("ref", ["&#9670;", "&#10003;", "&#169;", "&#8212;"])
def test_numeric_character_reference_is_not_a_hex_color(ref: str) -> None:
    assert _hex_errors(f'<div style="font-size: 80px;">{ref}</div>') == []


@pytest.mark.parametrize("color", ["#FF0000", "#3B82F6"])
def test_hex_color_next_to_a_character_reference_is_still_flagged(color: str) -> None:
    errors = _hex_errors(f'<div style="color: {color};">&#9670;</div>')
    assert errors == [f"Hardcoded hex color in inline style: {color}"]


@pytest.mark.parametrize(
    "attribute",
    [
        "style='color: #abc'",
        'STYLE = "color: #abc"',
        'style="' + "padding: var(--space-1); " * 5 + 'color: #abc"',
    ],
)
def test_inline_color_is_checked_throughout_the_attribute(attribute: str) -> None:
    assert _hex_errors(f"<span {attribute}>Title</span>") == [
        "Hardcoded hex color in inline style: #abc"
    ]


def test_inline_style_does_not_turn_nearby_text_or_attributes_into_css() -> None:
    html = '<a style="color: var(--color-link)" href="#abc">Issue #123</a>'
    assert _hex_errors(html) == []


def test_fallback_only_exempts_the_attribute_that_uses_it() -> None:
    html = (
        '<i style="color: var(--color-link, #abc)"></i><b style="color: #abc">Title</b>'
    )
    assert _hex_errors(html) == ["Hardcoded hex color in inline style: #abc"]


def test_style_markup_in_comments_and_script_strings_is_ignored() -> None:
    html = """<!-- <span style="color: #abc"> -->
    <script>const sample = '<b style="color: #def">';</script>
    <style>b { color: #123; }</style>"""
    assert _hex_errors(html) == ["Hardcoded hex color in <style>: #123"]


def test_no_brand_or_nearby_url_exemptions() -> None:
    html = (
        "<style>#abc { background: url(image.png); color: rgba(59,130,246,.5) }</style>"
    )
    assert _errors(html) == ["Hardcoded rgba color in <style>: rgba(59,130,246,.5)"]


def test_same_color_outside_fallback_is_detected() -> None:
    assert _hex_errors('<i style="color:var(--x,#abc);background:#abc"></i>') == [
        "Hardcoded hex color in inline style: #abc"
    ]


def test_selectors_comments_and_token_expressions() -> None:
    assert not _errors(
        "<style>#abc { /* #fff */ color: hsl(var(--brand)); background: url(#abc) }</style>"
    )
