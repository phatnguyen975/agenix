"""Integration checks for generation, embedding and source scanning."""

import subprocess
from pathlib import Path

import pytest

SKILL = Path(__file__).resolve().parents[2]


def run_tool(tool: str, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["node", str(SKILL / "scripts" / f"{tool}.cjs"), *args],
        encoding="utf-8",
        capture_output=True,
        check=False,
    )


@pytest.mark.parametrize(
    ("body", "message"),
    [
        ('{"a":{"$value":"{semantic.b}"},"b":{"$value":"{semantic.a}"}}', "Circular"),
        ('{"a":{"$value":"{primitive.missing}"}}', "Missing token"),
        ('{"a":{"$value":{"value":1,"unit":"px"}}}', "CSS string"),
        ('{"a-b":{"$value":1},"a":{"b":{"$value":2}}}', "Duplicate CSS"),
        ("{}", "No tokens"),
    ],
)
def test_invalid_config(tmp_path: Path, body: str, message: str) -> None:
    config = tmp_path / "input.json"
    _ = config.write_text('{"semantic":' + body + "}", encoding="utf-8")
    result = run_tool("generate-tokens", "--config", str(config))
    assert result.returncode == 1
    assert message in result.stderr
    assert not result.stdout


def test_generate_and_embed(tmp_path: Path) -> None:
    config = str(SKILL / "templates/design-tokens-starter.json")
    output = tmp_path / "theme colors.css"
    result = run_tool("generate-tokens", "--config", config, "-o", str(output))
    assert result.returncode == 0, result.stderr
    css = output.read_text(encoding="utf-8")
    assert ".dark {" in css
    assert run_tool("embed-tokens", "--css", str(output)).stdout == css
    wrapped = run_tool("embed-tokens", "--css", str(output), "--style")
    assert wrapped.stdout == f"<style>\n{css}\n</style>\n"
    mapping = run_tool("generate-tokens", "--config", config, "--format", "tailwind")
    assert '"primary-hover": "var(--color-primary-hover)"' in mapping.stdout


def test_preserve_input(tmp_path: Path) -> None:
    config = tmp_path / "input.json"
    text = '{"semantic":{"a":{"$value":"#fff"}}}'
    _ = config.write_text(text, encoding="utf-8")
    for flag, value in [("-o", str(config)), ("--format", "unknown")]:
        result = run_tool("generate-tokens", "--config", str(config), flag, value)
        assert result.returncode != 0
        assert config.read_text(encoding="utf-8") == text


def test_scan_empty_directory(tmp_path: Path) -> None:
    assert run_tool("validate-tokens", "--dir", str(tmp_path)).returncode == 2


def test_scan_mixed_declarations(tmp_path: Path) -> None:
    css = """/* #ddd */ #abc { color: var(--fg,#adb); background: #fff8;
    padding: 1px 8px .5rem; border-color: rgb(1 2 3); }"""
    _ = (tmp_path / "globals.css").write_text(css, encoding="utf-8")
    result = run_tool("validate-tokens", "--dir", str(tmp_path))
    assert result.returncode == 1
    assert "Found 4 potential" in result.stdout
    for literal in ("#fff8", "8px", ".5rem", "rgb(1 2 3)"):
        assert f"Found: {literal}" in result.stdout


@pytest.mark.parametrize("target", ["missing", "base"])
def test_invalid_theme(tmp_path: Path, target: str) -> None:
    config = tmp_path / "tokens.json"
    _ = config.write_text(
        '{"semantic":{"base":{"$value":"#fff"}}, "dark":{"semantic":{"'
        + target
        + '":{"$value":"{semantic.base}"}}}}',
        encoding="utf-8",
    )
    result = run_tool("generate-tokens", "--config", str(config))
    assert result.returncode == 1
    assert ("override" if target == "missing" else "Circular") in result.stderr


def test_embed_rejects_closing_tag(tmp_path: Path) -> None:
    css = tmp_path / "unsafe.css"
    _ = css.write_text("/* </STYLE> */", encoding="utf-8")
    result = run_tool("embed-tokens", "--css", str(css), "--style")
    assert result.returncode == 1
    assert not result.stdout
