"""Themes, defined once in themes.toml and rendered for Textual and for CSS."""

from __future__ import annotations

import os
import tomllib
from dataclasses import dataclass
from pathlib import Path

from textual.theme import Theme as TextualTheme

THEMES_FILE = Path(__file__).with_name("themes.toml")
DEFAULT_THEME = "sound-system"

FONTS = {
    "sans": '-apple-system, system-ui, "Helvetica Neue", sans-serif',
    "serif": 'Charter, "Iowan Old Style", Georgia, serif',
    "mono": 'ui-monospace, "SF Mono", Menlo, monospace',
}

# Background of the band across the top of each web page. CSS variables come from the theme.
MOTIF_BANDS = {
    "none": "none",
    "checker": "repeating-conic-gradient(var(--fg) 0% 25%, var(--bg) 0% 50%) 0 0 / 16px 16px",
    "stripes": "linear-gradient(var(--primary) 0 33.3%, var(--accent) 33.3% 66.6%, var(--secondary) 66.6%)",
    "scanlines": "repeating-linear-gradient(var(--primary) 0 2px, transparent 2px 4px)",
    "hairline": "linear-gradient(var(--accent), var(--accent)) center / 100% 2px no-repeat",
    "blocks": "repeating-linear-gradient(90deg, var(--primary) 0 28px, var(--secondary) 28px 56px)",
}


BAND_HEIGHTS = {"checker": "36px", "blocks": "18px"}


@dataclass(frozen=True)
class Theme:
    slug: str
    name: str
    dark: bool
    background: str
    surface: str
    panel: str
    foreground: str
    primary: str
    secondary: str
    accent: str
    font: str = "sans"
    motif: str = "none"
    boxy: bool = False


def load_themes() -> list[Theme]:
    """All themes, in file order. The first is the default."""
    data = tomllib.loads(THEMES_FILE.read_text(encoding="utf-8"))
    return [Theme(slug=slug, **values) for slug, values in data.items()]


def to_textual(theme: Theme) -> TextualTheme:
    return TextualTheme(
        name=theme.slug,
        dark=theme.dark,
        background=theme.background,
        surface=theme.surface,
        panel=theme.panel,
        foreground=theme.foreground,
        primary=theme.primary,
        secondary=theme.secondary,
        accent=theme.accent,
    )


def theme_css(themes: list[Theme]) -> str:
    """CSS custom properties per theme, selected by <html data-theme="slug">."""
    blocks = []
    for t in themes:
        blocks.append(
            f'[data-theme="{t.slug}"] {{ color-scheme: {"dark" if t.dark else "light"}; '
            f"--bg: {t.background}; --surface: {t.surface}; --panel: {t.panel}; "
            f"--fg: {t.foreground}; --primary: {t.primary}; --secondary: {t.secondary}; "
            f"--accent: {t.accent}; --font: {FONTS[t.font]}; "
            f"--band: {MOTIF_BANDS[t.motif]}; --band-h: {BAND_HEIGHTS.get(t.motif, '12px')}; }}"
        )
    blocks.append(BOXY_CSS)
    return "\n".join(blocks) + "\n"


BOXY_CSS = """\
[data-boxy="true"] body { letter-spacing: .01em; }
[data-boxy="true"] h1, [data-boxy="true"] h2 { text-transform: uppercase; letter-spacing: .06em; }
[data-boxy="true"] h2 { border: 3px solid var(--primary); border-width: 0 0 3px 12px; padding-left: .5rem; }
[data-boxy="true"] .instrument li a, [data-boxy="true"] blockquote, [data-boxy="true"] select {
  border-radius: 0; border: 3px solid var(--primary); }
[data-boxy="true"] th, [data-boxy="true"] td { border: 2px solid var(--primary); }
"""


# --- remembered choice for the TUI -------------------------------------------------


def settings_path() -> Path:
    override = os.environ.get("SYNTH_WORKFLOWS_CONFIG")
    if override:
        return Path(override)
    base = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config"))
    return base / "synth-workflows" / "settings.toml"


def saved_theme() -> str:
    path = settings_path()
    if path.exists():
        slug = tomllib.loads(path.read_text(encoding="utf-8")).get("theme")
        if slug in {t.slug for t in load_themes()}:
            return slug
    return DEFAULT_THEME


def save_theme(slug: str) -> None:
    path = settings_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f'theme = "{slug}"\n', encoding="utf-8")
