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
from synth_workflows.genres import load_genre_index
from synth_workflows.glossary import glossary_html, link_terms, load_glossary
from synth_workflows.themes import DEFAULT_THEME, Theme, load_themes

# Paper Pro screen: 1620 x 2160 px at 229 ppi.
PAGE_SIZE_MM = (1620 / 229 * 25.4, 2160 / 229 * 25.4)

_md = MarkdownIt("commonmark", {"html": False}).enable("table")


def build_pdf(devices_root: Path, out: Path, theme: str = DEFAULT_THEME) -> Path:
    themes = {t.slug: t for t in load_themes()}
    chosen = themes.get(theme, themes[DEFAULT_THEME])
    HTML(string=_document(devices_root, chosen)).write_pdf(out)
    return out


def _document(root: Path, theme: Theme) -> str:
    catalog = load_catalog(root)
    genres = load_genre_index(root, catalog, with_book=False)
    terms = load_glossary(root.parent / "GLOSSARY.md")
    contents, sections = [], []
    if genres:
        contents.append('<p class="kind"><a href="#genres">Genre index</a></p>')
    if terms:
        contents.append('<p class="kind"><a href="#glossary">Glossary</a></p>')
    ordered = []
    for label, devices in group_by_kind(catalog):
        if label:
            contents.append(f'<p class="kind">{html.escape(label)}</p>')
        ordered += devices
        for device in devices:
            contents.append(_contents_entry(device))
    for device in ordered:
        for i, workflow in enumerate(device.workflows):
            anchor = f"{device.slug}--{workflow.slug}"
            markdown = workflow.fit(80) if workflow.fit else workflow.markdown
            label_class = "device" if i == 0 else "device again"
            sections.append(
                f'<section class="workflow" id="{anchor}">'
                f'<p class="{label_class}" data-name="{html.escape(device.name)}">'
                f"{html.escape(device.name)} "
                f'<span class="maker">{html.escape(device.maker)}</span></p>'
                f"{_md.render(link_terms(markdown, terms, lambda t: f'#term-{t}'))}</section>"
            )
    if terms:
        sections.append(
            f'<section id="glossary"><h1>Glossary</h1>{glossary_html(terms, "term-")}</section>'
        )
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Synth Workflows</title>
<style>{_css(theme)}</style></head>
<body>
<div class="lines"></div>
<a class="back" href="#contents">‹ Contents</a>
<section id="contents"><h1>Synth Workflows</h1>{''.join(contents)}</section>
{_genre_index(genres)}
{''.join(sections)}
</body></html>"""


def _genre_index(genres) -> str:
    """One section listing each genre's grooves and workflows, all linked."""
    if not genres:
        return ""
    rows = []
    for g in genres:
        grooves = [f'<a href="#grooves--{quote(s)}">{html.escape(t)}</a>' for s, t in g.grooves]
        devices = [
            f'<a href="#{w.device_slug}--{w.slug}">{html.escape(w.device)}</a>'
            for w in g.workflows
        ]
        lines = [f"<b>Grooves:</b> {' · '.join(grooves)}"] if grooves else []
        lines += [f"<b>Workflows:</b> {' · '.join(devices)}"] if devices else []
        rows.append(f"<h2>{html.escape(g.name)}</h2><p>{'<br>'.join(lines)}</p>")
    return f'<section id="genres"><h1>Genre index</h1>{"".join(rows)}</section>'


def _contents_entry(device) -> str:
    items = "".join(
        f'<li><a href="#{device.slug}--{w.slug}">{html.escape(w.title)}</a></li>'
        for w in device.workflows
    )
    return (
        f'<h2>{html.escape(device.name)} <span class="maker">'
        f"{html.escape(device.maker)}</span></h2><ul>{items}</ul>"
    )


def _css(theme: Theme) -> str:
    w, h = PAGE_SIZE_MM
    watermark = _watermark(theme)
    # A page background only covers the area inside the margins, so tapered
    # lines go on a fixed element (repeated on every page) that reaches the edges.
    background = f'background: url("{watermark}") repeat;' if watermark and theme.motif not in LINES else ""
    lines = (f'background: url("{watermark}") no-repeat 0 0 / 100% 100%;'
             if watermark and theme.motif in LINES else "display: none;")
    return f"""
@page {{
  size: {w:.2f}mm {h:.2f}mm; margin: 16mm 12mm 12mm; {background}
  @top-left {{ content: element(back); }}
  @bottom-right {{ content: counter(page); font: 9pt serif; color: #666; }}
}}
body {{ font: 11.5pt/1.45 Charter, "Iowan Old Style", Georgia, serif; color: #000; }}
a {{ color: #000; }}
.lines {{ position: fixed; top: -16mm; left: -12mm; width: {w:.2f}mm; height: {h:.2f}mm;
          z-index: -1; {lines} }}
.back {{ position: running(back); font: 10pt sans-serif; text-decoration: none; }}
#contents h1 {{ bookmark-level: none; font-size: 22pt; }}
#contents h2 {{ bookmark-level: none; font-size: 14pt; margin: .9em 0 .2em; }}
#contents .kind {{ font: bold 9pt sans-serif; letter-spacing: .12em; text-transform: uppercase;
                   margin: 1.6em 0 0; color: #444; }}
#genres, #glossary {{ page-break-before: always; }}
#glossary h1 {{ bookmark-level: 1; font-size: 20pt; }}
#glossary h2 {{ bookmark-level: none; font-size: 13pt; margin: .9em 0 .2em; border-bottom: 1px solid #000; }}
#glossary dt {{ font-weight: bold; margin-top: .5em; break-after: avoid; }}
#glossary dd {{ margin: 0 0 0 1em; font-size: 11pt; break-inside: avoid; }}
#glossary .avoid {{ font-style: italic; color: #555; }}
.workflow a[href^="#term-"] {{ color: inherit; text-decoration: underline dotted; }}
#genres h1 {{ bookmark-level: 1; font-size: 20pt; }}
#genres h2 {{ bookmark-level: none; font-size: 13pt; margin: .8em 0 .2em; }}
#genres p {{ font-size: 11pt; line-height: 1.6; }}
#genres a, #contents .kind a {{ text-decoration: none; color: inherit; }}
#contents ul {{ list-style: none; padding: 0; }}
#contents li {{ margin: .25em 0; font-size: 12.5pt; }}
#contents li a {{ text-decoration: none; display: block; padding: .15em 0; }}
#contents li a::after {{ content: leader('.') target-counter(attr(href), page); }}
.workflow {{ break-before: page; }}
.device {{ bookmark-level: 1; bookmark-label: attr(data-name); font: bold 10pt sans-serif;
               text-transform: uppercase; letter-spacing: .08em; margin: 0; }}
.device.again {{ bookmark-level: none; }}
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
/* Groove grids and routing trees: small enough for ~85 columns, and wrapped
   rather than cut off at the page edge if a line is longer still. */
pre {{ font-size: 9.5pt; white-space: pre-wrap; break-inside: avoid; }}
"""


# Horizontal-line motifs: (spacing in px, [(line thickness px, colour key, opacity)]).
# They are drawn once per page, 5x thick at the top and thinning to nothing
# two-thirds of the way down, instead of as a repeating tile.
LINES = {
    "stripes": (18, [(1.2, "primary", .22), (1.2, "accent", .22), (1.2, "secondary", .22)]),
    "scanlines": (6, [(1, "primary", .07)]),
    "hairline": (72, [(.8, "accent", .25)]),
}
TOP_THICKNESS = 5
FADE_AT = 2 / 3


def _tapered_lines(theme: Theme) -> str:
    """One page of horizontal lines, thickest at the top, gone two-thirds down."""
    width, height = (mm / 25.4 * 96 for mm in PAGE_SIZE_MM)
    spacing, cycle = LINES[theme.motif]
    end = height * FADE_AT
    rects, y, i = [], spacing / 2, 0
    while y < end:
        thickness, colour, opacity = cycle[i % len(cycle)]
        h = TOP_THICKNESS * thickness * (1 - y / end)
        rects.append(f'<rect y="{y:.2f}" width="{width:.2f}" height="{h:.3f}" '
                     f'fill="{getattr(theme, colour)}" opacity="{opacity}"/>')
        y, i = y + spacing, i + 1
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width:.2f} {height:.2f}" '
            f'preserveAspectRatio="none">{"".join(rects)}</svg>')


def _watermark(theme: Theme) -> str | None:
    """The theme's motif, kept very faint: tapered lines, or a tiny repeating tile."""
    if theme.motif in LINES:
        return "data:image/svg+xml," + quote(_tapered_lines(theme))
    fg, p = theme.foreground, theme.primary
    tiles = {
        "checker": (24, 24, f'<g fill="{fg}" opacity=".035"><rect width="12" height="12"/>'
                            f'<rect x="12" y="12" width="12" height="12"/></g>'),
        "blocks": (64, 64, f'<rect width="32" height="64" fill="{p}" opacity=".04"/>'),
    }
    if theme.motif not in tiles:
        return None
    width, height, body = tiles[theme.motif]
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">{body}</svg>'
    return "data:image/svg+xml," + quote(svg)
