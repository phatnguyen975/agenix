"""Tests for tailwind_config_gen.py"""

import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from ..tailwind_config_gen import TailwindConfigGenerator


class TestTailwindConfigGenerator:
    """Test TailwindConfigGenerator class."""

    def test_init_default_typescript(self) -> None:
        """Test initialization with default settings."""
        generator = TailwindConfigGenerator()
        assert generator.typescript is True
        assert generator.framework == "react"

    def test_init_javascript(self) -> None:
        """Test initialization for JavaScript config."""
        generator = TailwindConfigGenerator(typescript=False)
        assert generator.typescript is False

    def test_init_framework(self) -> None:
        """Test initialization with different frameworks."""
        for framework in ["react", "vue", "svelte", "nextjs"]:
            generator = TailwindConfigGenerator(framework=framework)
            assert generator.framework == framework

    def test_default_output_path_typescript(self) -> None:
        """Test default output path for TypeScript."""
        generator = TailwindConfigGenerator(typescript=True)
        assert generator.output_path.name == "tailwind.config.ts"

    def test_default_output_path_javascript(self) -> None:
        """Test default output path for JavaScript."""
        generator = TailwindConfigGenerator(typescript=False)
        assert generator.output_path.name == "tailwind.config.js"

    def test_custom_output_path(self, tmp_path: Path) -> None:
        """Test custom output path."""
        custom_path = tmp_path / "custom-config.ts"
        generator = TailwindConfigGenerator(output_path=custom_path)
        assert generator.output_path == custom_path

    def test_base_config_structure(self) -> None:
        """Test base configuration structure."""
        generator = TailwindConfigGenerator()
        config = generator.config

        assert config["darkMode"] == "class"
        assert "content" in config
        assert "theme" in config
        assert "plugins" in config
        assert "extend" in config["theme"]

    def test_default_content_paths_react(self) -> None:
        """Test default content paths for React."""
        generator = TailwindConfigGenerator(framework="react")
        paths = generator.config["content"]

        assert any("src/**/*.{js,jsx,ts,tsx}" in p for p in paths)
        assert any("index.html" in p for p in paths)

    def test_default_content_paths_nextjs(self) -> None:
        """Test default content paths for Next.js."""
        generator = TailwindConfigGenerator(framework="nextjs")
        paths = generator.config["content"]

        assert any("src/**" in p for p in paths)
        assert any("app/**" in p for p in paths)
        assert any("pages/**" in p for p in paths)
        assert any("components/**" in p for p in paths)

    def test_default_content_paths_vue(self) -> None:
        """Test default content paths for Vue."""
        generator = TailwindConfigGenerator(framework="vue")
        paths = generator.config["content"]

        assert any("vue" in p for p in paths)

    def test_add_colors(self) -> None:
        """Test adding custom colors."""
        generator = TailwindConfigGenerator()
        colors = {"brand": "#3b82f6", "accent": "#8b5cf6"}
        generator.add_colors(colors)

        assert "colors" in generator.config["theme"]["extend"]
        assert generator.config["theme"]["extend"]["colors"]["brand"] == "#3b82f6"
        assert generator.config["theme"]["extend"]["colors"]["accent"] == "#8b5cf6"

    def test_add_colors_multiple_times(self) -> None:
        """Test adding colors multiple times."""
        generator = TailwindConfigGenerator()

        generator.add_colors({"brand": "#3b82f6"})
        generator.add_colors({"accent": "#8b5cf6"})

        assert "colors" in generator.config["theme"]["extend"]
        colors = generator.config["theme"]["extend"]["colors"]
        assert "brand" in colors
        assert "accent" in colors

    def test_add_color_palette(self) -> None:
        """Test adding full color palette."""
        generator = TailwindConfigGenerator()
        generator.add_color_palette("brand", "#3b82f6")

        assert "colors" in generator.config["theme"]["extend"]
        brand = generator.config["theme"]["extend"]["colors"]["brand"]

        assert isinstance(brand, dict)
        assert "50" in brand
        assert "500" in brand
        assert "950" in brand
        assert brand["500"] == "var(--color-brand-500, #3b82f6)"

    def test_add_fonts(self) -> None:
        """Test adding custom fonts."""
        generator = TailwindConfigGenerator()
        fonts = {
            "sans": ["Inter", "system-ui", "sans-serif"],
            "display": ["Playfair Display", "serif"],
        }
        generator.add_fonts(fonts)

        assert "fontFamily" in generator.config["theme"]["extend"]
        font_family = generator.config["theme"]["extend"]["fontFamily"]
        assert font_family["sans"] == ["Inter", "system-ui", "sans-serif"]
        assert font_family["display"] == ["Playfair Display", "serif"]

    def test_add_spacing(self) -> None:
        """Test adding custom spacing."""
        generator = TailwindConfigGenerator()
        spacing = {"18": "4.5rem", "navbar": "4rem"}
        generator.add_spacing(spacing)

        assert "spacing" in generator.config["theme"]["extend"]
        spacing_config = generator.config["theme"]["extend"]["spacing"]
        assert spacing_config["18"] == "4.5rem"
        assert spacing_config["navbar"] == "4rem"

    def test_add_breakpoints(self) -> None:
        """Test adding custom breakpoints."""
        generator = TailwindConfigGenerator()
        breakpoints = {"3xl": "1920px", "tablet": "768px"}
        generator.add_breakpoints(breakpoints)

        assert "screens" in generator.config["theme"]["extend"]
        screens = generator.config["theme"]["extend"]["screens"]
        assert screens["3xl"] == "1920px"
        assert screens["tablet"] == "768px"

    def test_add_plugins(self) -> None:
        """Test adding plugins."""
        generator = TailwindConfigGenerator()
        plugins = ["@tailwindcss/typography", "@tailwindcss/forms"]
        generator.add_plugins(plugins)

        assert "@tailwindcss/typography" in generator.config["plugins"]
        assert "@tailwindcss/forms" in generator.config["plugins"]

    @pytest.mark.parametrize("plugin", ["pkg/../other", "bad'plugin", "plugin\n"])
    def test_invalid_plugin_rejected(self, plugin: str) -> None:
        generator = TailwindConfigGenerator()
        generator.add_plugins([plugin])
        with pytest.raises(ValueError, match="Invalid plugin name"):
            _ = generator.generate_config_string()

    def test_add_plugins_no_duplicates(self) -> None:
        """Test that adding same plugin twice doesn't duplicate."""
        generator = TailwindConfigGenerator()
        generator.add_plugins(["@tailwindcss/typography"])
        generator.add_plugins(["@tailwindcss/typography"])

        count = generator.config["plugins"].count("@tailwindcss/typography")
        assert count == 1

    def test_recommend_plugins(self) -> None:
        """Test plugin recommendations."""
        generator = TailwindConfigGenerator()
        recommendations = generator.recommend_plugins()

        assert all(plugin.strip() for plugin in recommendations)
        assert "tailwindcss-animate" in recommendations

    def test_recommend_plugins_nextjs(self) -> None:
        """Test plugin recommendations for Next.js."""
        generator = TailwindConfigGenerator(framework="nextjs")
        recommendations = generator.recommend_plugins()

        assert "@tailwindcss/typography" in recommendations

    def test_generate_typescript_config(self) -> None:
        """Test generating TypeScript configuration."""
        generator = TailwindConfigGenerator(typescript=True)
        config = generator.generate_config_string()

        assert "import type { Config } from 'tailwindcss'" in config
        assert "const config: Config" in config
        assert "export default config" in config

    def test_generate_javascript_config(self) -> None:
        """Test generating JavaScript configuration."""
        generator = TailwindConfigGenerator(typescript=False)
        config = generator.generate_config_string()

        assert "module.exports" in config
        assert "@type" in config

    def test_generate_config_with_colors(self) -> None:
        """Test generating config with custom colors."""
        generator = TailwindConfigGenerator()
        generator.add_colors({"brand": "#3b82f6"})
        config = generator.generate_config_string()

        assert "colors" in config
        assert "brand" in config

    def test_generate_config_with_plugins(self) -> None:
        """Test generating config with plugins."""
        generator = TailwindConfigGenerator()
        generator.add_plugins(["tailwindcss-animate"])
        config = generator.generate_config_string()

        assert "plugins:" in config
        assert "require('tailwindcss-animate')" in config

    def test_validate_config_valid(self) -> None:
        """Test validating valid configuration."""
        generator = TailwindConfigGenerator()
        valid, _ = generator.validate_config()

        assert valid is True

    def test_validate_config_no_content(self) -> None:
        """Test validating config with no content paths."""
        generator = TailwindConfigGenerator()
        generator.config["content"] = []

        valid, message = generator.validate_config()

        assert valid is False
        assert "No content paths" in message

    def test_validate_config_empty_theme(self) -> None:
        """Test validating config with empty theme extensions."""
        generator = TailwindConfigGenerator()
        # Default has empty theme.extend

        valid, message = generator.validate_config()

        assert valid is True
        assert "Warning" in message

    def test_write_config(self, tmp_path: Path) -> None:
        """Test writing configuration to file."""
        output_path = tmp_path / "tailwind.config.ts"
        generator = TailwindConfigGenerator(output_path=output_path)

        success, message = generator.write_config()

        assert success is True
        assert output_path.exists()
        assert "written to" in message

    def test_write_config_creates_content(self, tmp_path: Path) -> None:
        """Test that written config contains expected content."""
        output_path = tmp_path / "tailwind.config.ts"
        generator = TailwindConfigGenerator(output_path=output_path)
        generator.add_colors({"brand": "#3b82f6"})

        assert generator.write_config()[0]

        content = output_path.read_text()
        assert "import type { Config }" in content
        assert "brand" in content

    def test_write_config_refuses_to_overwrite_existing_file(
        self, tmp_path: Path
    ) -> None:
        """Existing project configuration must be preserved by default."""
        output_path = tmp_path / "tailwind.config.ts"
        existing = "// existing project config\nexport default { theme: {} }\n"
        _ = output_path.write_text(existing)
        generator = TailwindConfigGenerator(output_path=output_path)

        success, message = generator.write_config()

        assert success is False
        assert "already exists" in message
        assert "--force" in message
        assert output_path.read_text() == existing

    def test_write_config_force_overwrites_existing_file(self, tmp_path: Path) -> None:
        """An explicit force opt-in permits replacing an existing config."""
        output_path = tmp_path / "tailwind.config.ts"
        _ = output_path.write_text("// existing project config\n")
        generator = TailwindConfigGenerator(output_path=output_path, force=True)
        generator.add_colors({"brand": "#3b82f6"})

        success, message = generator.write_config()

        assert success is True
        assert "written to" in message
        assert "brand" in output_path.read_text()

    @pytest.mark.parametrize(
        "args, name", [([], "tailwind.config.ts"), (["--js"], "tailwind.config.js")]
    )
    def test_cli_prints_config_directive_for_tailwind_v4(
        self, tmp_path: Path, args: list[str], name: str
    ) -> None:
        """Tailwind v4 ignores the config until the CSS file loads it with @config."""
        script = Path(__file__).parent.parent / "tailwind_config_gen.py"

        result = subprocess.run(
            [sys.executable, str(script), "--colors", "brand:#3b82f6", *args],
            cwd=tmp_path,
            check=False,
            capture_output=True,
            text=True,
        )

        assert result.returncode == 0, result.stderr
        assert (tmp_path / name).exists()
        assert f'@config "../{name}";' in result.stdout

    def test_cli_refuses_existing_config_without_force(self, tmp_path: Path) -> None:
        """The CLI must return non-zero and preserve an existing default target."""
        output_path = tmp_path / "tailwind.config.ts"
        existing = "// existing project config\n"
        _ = output_path.write_text(existing)
        script = Path(__file__).parent.parent / "tailwind_config_gen.py"

        result = subprocess.run(
            [sys.executable, str(script), "--colors", "brand:#3b82f6"],
            cwd=tmp_path,
            check=False,
            capture_output=True,
            text=True,
        )

        assert result.returncode == 1
        assert "already exists" in result.stderr
        assert "--force" in result.stderr
        assert "@config" not in result.stdout
        assert output_path.read_text() == existing

    def test_cli_refuses_sibling_config_extension_without_force(
        self, tmp_path: Path
    ) -> None:
        """A default .ts write must not create a second config beside .js."""
        existing_path = tmp_path / "tailwind.config.js"
        existing = "// existing JavaScript project config\nmodule.exports = {}\n"
        _ = existing_path.write_text(existing)
        output_path = tmp_path / "tailwind.config.ts"
        script = Path(__file__).parent.parent / "tailwind_config_gen.py"

        result = subprocess.run(
            [sys.executable, str(script), "--colors", "brand:#3b82f6"],
            cwd=tmp_path,
            check=False,
            capture_output=True,
            text=True,
        )

        assert result.returncode == 1
        assert "tailwind.config.js" in result.stderr
        assert "--force" in result.stderr
        assert existing_path.read_text() == existing
        assert not output_path.exists()

    @pytest.mark.parametrize("name", ["tailwind.config.cts", "tailwind.config.mts"])
    def test_cli_refuses_ts_beside_cts_or_mts_config(
        self, tmp_path: Path, name: str
    ) -> None:
        """Tailwind loads tailwind.config.ts before .cts/.mts, so a new .ts would win."""
        existing_path = tmp_path / name
        existing = "// existing TypeScript project config\nexport default {}\n"
        _ = existing_path.write_text(existing)
        script = Path(__file__).parent.parent / "tailwind_config_gen.py"

        result = subprocess.run(
            [sys.executable, str(script), "--colors", "brand:#3b82f6"],
            cwd=tmp_path,
            check=False,
            capture_output=True,
            text=True,
        )

        assert result.returncode == 1
        assert name in result.stderr
        assert existing_path.read_text() == existing
        assert not (tmp_path / "tailwind.config.ts").exists()

    def test_cli_force_allows_target_beside_sibling_config(
        self, tmp_path: Path
    ) -> None:
        """The explicit force opt-in also overrides cross-extension detection."""
        existing_path = tmp_path / "tailwind.config.js"
        existing = "// existing JavaScript project config\nmodule.exports = {}\n"
        _ = existing_path.write_text(existing)
        output_path = tmp_path / "tailwind.config.ts"
        script = Path(__file__).parent.parent / "tailwind_config_gen.py"

        result = subprocess.run(
            [
                sys.executable,
                str(script),
                "--colors",
                "brand:#3b82f6",
                "--force",
            ],
            cwd=tmp_path,
            check=False,
            capture_output=True,
            text=True,
        )

        assert result.returncode == 0, result.stderr
        assert existing_path.read_text() == existing
        assert "brand" in output_path.read_text()

    def test_cli_force_overwrites_existing_config(self, tmp_path: Path) -> None:
        """The CLI must wire --force through to the generator."""
        output_path = tmp_path / "tailwind.config.ts"
        _ = output_path.write_text("// existing project config\n")
        script = Path(__file__).parent.parent / "tailwind_config_gen.py"

        result = subprocess.run(
            [
                sys.executable,
                str(script),
                "--colors",
                "brand:#3b82f6",
                "--force",
            ],
            cwd=tmp_path,
            check=False,
            capture_output=True,
            text=True,
        )

        assert result.returncode == 0, result.stderr
        assert "brand" in output_path.read_text()

    def test_write_config_invalid_path(self, tmp_path: Path) -> None:
        """Test writing config to invalid path."""
        generator = TailwindConfigGenerator(
            output_path=tmp_path / "missing" / "config.ts"
        )

        success, message = generator.write_config()

        assert success is False
        assert "Failed to write" in message

    def test_full_configuration_typescript(self, tmp_path: Path) -> None:
        """Test generating complete TypeScript configuration."""
        output_path = tmp_path / "tailwind.config.ts"
        generator = TailwindConfigGenerator(
            typescript=True, framework="nextjs", output_path=output_path
        )

        # Add various customizations
        generator.add_colors({"brand": "#3b82f6", "accent": "#8b5cf6"})
        generator.add_fonts({"sans": ["Inter", "sans-serif"]})
        generator.add_spacing({"navbar": "4rem"})
        generator.add_breakpoints({"3xl": "1920px"})
        generator.add_plugins(["tailwindcss-animate"])

        success, _ = generator.write_config()
        assert success is True

        content = output_path.read_text()

        # Verify all customizations are present
        assert "brand" in content
        assert "accent" in content
        assert "Inter" in content
        assert "navbar" in content
        assert "3xl" in content
        assert "tailwindcss-animate" in content

    def test_full_configuration_javascript(self, tmp_path: Path) -> None:
        """Test generating complete JavaScript configuration."""
        output_path = tmp_path / "tailwind.config.js"
        generator = TailwindConfigGenerator(
            typescript=False, framework="react", output_path=output_path
        )

        generator.add_colors({"primary": "#3b82f6"})
        generator.add_plugins(["@tailwindcss/forms"])

        success, _ = generator.write_config()
        assert success is True

        content = output_path.read_text()

        assert "module.exports" in content
        assert "primary" in content
        assert "@tailwindcss/forms" in content


def _strip_to_object(config_str: str) -> str:
    """Reduce a generated TS/JS config to a bare assignable object so it can be
    handed to `node --check` without a TypeScript loader."""
    lines: list[str] = []
    for line in config_str.splitlines():
        if line.startswith("import type"):
            continue
        if line.strip() == "export default config":
            continue
        line = line.replace("const config: Config =", "const config =")
        line = line.replace("module.exports =", "const config =")
        lines.append(line)
    return "\n".join(lines)


class TestGeneratedConfigIsValidJs:
    """Regression guard for the missing-comma bug between the ``theme`` block and
    ``plugins`` that produced syntactically invalid config files. The data-shape
    tests above all passed while the emitted string was unparseable, so these
    tests validate the serialized output itself."""

    @pytest.mark.parametrize("typescript", [True, False])
    def test_property_before_plugins_is_comma_terminated(
        self, typescript: bool
    ) -> None:
        """The property preceding ``plugins`` must end with a comma (pure-Python
        check, so the regression is caught even where node is unavailable)."""
        generator = TailwindConfigGenerator(typescript=typescript)
        generator.add_colors({"brand": "#6366F1"})
        generator.add_breakpoints({"3xl": "1920px"})
        config = generator.generate_config_string()

        assert "}\n  plugins:" not in config, "missing comma before plugins"
        assert "},\n  plugins:" in config

    @pytest.mark.parametrize("typescript", [True, False])
    def test_node_check_parses_generated_config(
        self, typescript: bool, tmp_path: Path
    ) -> None:
        """The emitted config parses as valid JS via ``node --check``."""
        node = shutil.which("node")
        if not node:
            pytest.skip("node not available")

        generator = TailwindConfigGenerator(typescript=typescript)
        generator.add_colors({"brand": "#6366F1", "accent": "#10B981"})
        generator.add_fonts({"sans": ["Inter"]})
        generator.add_breakpoints({"3xl": "1920px"})
        generator.add_plugins(["tailwindcss-animate"])

        snippet = _strip_to_object(generator.generate_config_string())
        path = tmp_path / "config.cjs"
        _ = path.write_text(snippet)

        result = subprocess.run(
            [node, "--check", str(path)], check=False, capture_output=True, text=True
        )
        assert result.returncode == 0, result.stderr
