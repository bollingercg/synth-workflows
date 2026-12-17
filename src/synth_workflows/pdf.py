"""A PDF of every enabled workflow, sized for the reMarkable Paper Pro.

Text is always the E-ink Paper look: black serif on white. The chosen theme only
adds a very faint watermark (its motif) behind every page. The contents page and
the "Contents" link on every page are internal PDF links; headings become the
PDF's bookmarks.
"""

from __future__ import annotations

import html
from pathlib import Path
from urllib.parse import quote

from markdown_it import MarkdownIt
from weasyprint import HTML

from synth_workflows.catalog import group_by_kind, load_catalog
from synth_workflows.themes import DEFAULT_THEME, Theme, load_themes

# Paper Pro screen: 1620 x 2160 px at 229 ppi.
PAGE_SIZE_MM = (1620 / 229 * 25.4, 2160 / 229 * 25.4)

_md = MarkdownIt("commonmark", {"html": False}).enable("table")


def build_pdf(instruments_root: Path, out: Path, theme: str = DEFAULT_THEME) -> Path:
    themes = {t.slug: t for t in load_themes()}
    chosen = themes.get(theme, themes[DEFAULT_THEME])
    HTML(string=_document(instruments_root, chosen)).write_pdf(out)
    return out


def _document(root: Path, theme: Theme) -> str:
    catalog = load_catalog(root)
    contents, sections = [], []
    ordered = []
    for label, instruments in group_by_kind(catalog):
        if label:
            contents.append(f'<p class="kind">{html.escape(label)}</p>')
        ordered += instruments
        for instrument in instruments:
            contents.append(_contents_entry(instrument))
    for instrument in ordered:
        for i, workflow in enumerate(instrument.workflows):
            anchor = f"{instrument.slug}--{workflow.slug}"
            label_class = "instrument" if i == 0 else "instrument again"
            sections.append(
                f'<section class="workflow" id="{anchor}">'
                f'<p class="{label_class}" data-name="{html.escape(instrument.name)}">'
                f"{html.escape(instrument.name)} "
                f'<span class="maker">{html.escape(instrument.maker)}</span></p>'
                f"{_md.render(workflow.markdown)}</section>"
            )
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Synth Workflows</title>
<style>{_css(theme)}</style></head>
<body>
<a class="back" href="#contents">‹ Contents</a>
<section id="contents"><h1>Synth Workflows</h1>{''.join(contents)}</section>
{''.join(sections)}
</body></html>"""


def _contents_entry(instrument) -> str:
    items = "".join(
        f'<li><a href="#{instrument.slug}--{w.slug}">{html.escape(w.title)}</a></li>'
        for w in instrument.workflows
    )
    return (
        f'<h2>{html.escape(instrument.name)} <span class="maker">'
        f"{html.escape(instrument.maker)}</span></h2><ul>{items}</ul>"
    )


def _css(theme: Theme) -> str:
    w, h = PAGE_SIZE_MM
    watermark = _watermark(theme)
    background = f'background: url("{watermark}") repeat;' if watermark else ""
    return f"""
@page {{
  size: {w:.2f}mm {h:.2f}mm; margin: 16mm 12mm 12mm; {background}
  @top-left {{ content: element(back); }}
  @bottom-right {{ content: counter(page); font: 9pt serif; color: #666; }}
}}
body {{ font: 11.5pt/1.45 Charter, "Iowan Old Style", Georgia, serif; color: #000; }}
a {{ color: #000; }}
.back {{ position: running(back); font: 10pt sans-serif; text-decoration: none; }}
#contents h1 {{ bookmark-level: none; font-size: 22pt; }}
#contents h2 {{ bookmark-level: none; font-size: 14pt; margin: .9em 0 .2em; }}
#contents .kind {{ font: bold 9pt sans-serif; letter-spacing: .12em; text-transform: uppercase;
                   margin: 1.6em 0 0; color: #444; }}
#contents ul {{ list-style: none; padding: 0; }}
#contents li {{ margin: .25em 0; font-size: 12.5pt; }}
#contents li a {{ text-decoration: none; display: block; padding: .15em 0; }}
#contents li a::after {{ content: leader('.') target-counter(attr(href), page); }}
.workflow {{ break-before: page; }}
.instrument {{ bookmark-level: 1; bookmark-label: attr(data-name); font: bold 10pt sans-serif;
               text-transform: uppercase; letter-spacing: .08em; margin: 0; }}
.instrument.again {{ bookmark-level: none; }}
.maker {{ font-weight: normal; color: #555; }}
.workflow h1 {{ bookmark-level: 2; font-size: 19pt; margin: .2em 0 .6em; }}
.workflow h2 {{ bookmark-level: none; font-size: 13.5pt; border-bottom: 1px solid #000;
               padding-bottom: 2pt; break-after: avoid; }}
.workflow h3 {{ bookmark-level: none; }}
table {{ border-collapse: collapse; width: 100%; font-size: 10.5pt; }}
th, td {{ border: 1px solid #000; padding: 3pt 5pt; text-align: left; vertical-align: top; }}
th {{ background: #eee; }}
blockquote {{ border-left: 3pt solid #000; margin: .8em 0; padding: .2em .8em; background: #f4f4f4; }}
li {{ margin: .25em 0; }}
tr, blockquote, li {{ break-inside: avoid; }}
"""


def _watermark(theme: Theme) -> str | None:
    """A tiny SVG tile of the theme's motif, kept very faint."""
    fg, p, s, a = theme.foreground, theme.primary, theme.secondary, theme.accent
    tiles = {
        "checker": (24, 24, f'<g fill="{fg}" opacity=".035"><rect width="12" height="12"/>'
                            f'<rect x="12" y="12" width="12" height="12"/></g>'),
        "stripes": (40, 54, f'<g opacity=".22"><rect y="8" width="40" height="1.2" fill="{p}"/>'
                            f'<rect y="26" width="40" height="1.2" fill="{a}"/>'
                            f'<rect y="44" width="40" height="1.2" fill="{s}"/></g>'),
        "scanlines": (8, 6, f'<rect width="8" height="1" fill="{p}" opacity=".07"/>'),
        "hairline": (40, 72, f'<rect width="40" height=".8" fill="{a}" opacity=".25"/>'),
        "blocks": (64, 64, f'<rect width="32" height="64" fill="{p}" opacity=".04"/>'),
    }
    if theme.motif not in tiles:
        return None
    width, height, body = tiles[theme.motif]
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">{body}</svg>'
    return "data:image/svg+xml," + quote(svg)
