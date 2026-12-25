"""Static site for the iPad: plain HTML pages built from the same Markdown files.

All links are relative, so the site works at a domain root (Cloudflare Pages)
or under a subpath (GitHub Pages project sites). A small service worker caches
every page so the site works offline after the first visit.
"""

from __future__ import annotations

import hashlib
import html
import json
import shutil
from pathlib import Path

from markdown_it import MarkdownIt

from synth_workflows.catalog import Device, group_by_kind, load_catalog
from synth_workflows.genres import Match, load_genre_index
from synth_workflows.glossary import glossary_html, link_terms, load_glossary
from synth_workflows.themes import DEFAULT_THEME, load_themes, theme_css

_md = MarkdownIt("commonmark", {"html": False}).enable("table")

STYLE = """\
.glossary dt { font-weight: bold; margin-top: .9rem; scroll-margin-top: 1rem; } .glossary dd { margin: .2rem 0 0 0; } .glossary .avoid { display: block; opacity: .7; font-style: italic; font-size: .92em; } .glossary dt:target, .glossary dt:target + dd { background: color-mix(in srgb, currentColor 10%, transparent); }
#genre-filter { width: 100%; box-sizing: border-box; font-size: 1.1rem; padding: .6rem .8rem; margin: .4rem 0 .8rem; border-radius: 8px; border: 1px solid currentColor; background: transparent; color: inherit; }
* { box-sizing: border-box; }
html { background: var(--bg); color: var(--fg); }
body { font: 18px/1.55 var(--font); margin: 0; padding: 0 0 4rem; }
body::before { content: ""; display: block; height: var(--band-h); background: var(--band); }
main { margin: 0 auto; max-width: 46rem; padding: max(1rem, env(safe-area-inset-top)) 1.25rem 0; }
a { color: var(--primary); }
nav.back { margin-bottom: 1rem; }
nav.back a { display: inline-block; padding: .6rem 0; font-weight: 600; text-decoration: none; }
h1 { line-height: 1.2; color: var(--primary); }
h2 { margin-top: 2rem; border-bottom: 2px solid var(--secondary); padding-bottom: .25rem; }
li { margin: .35rem 0; }
table { border-collapse: collapse; width: 100%; display: block; overflow-x: auto; }
th { background: var(--surface); }
th, td { border: 1px solid var(--secondary); padding: .4rem .6rem; text-align: left; vertical-align: top; }
blockquote { margin: 1rem 0; padding: .5rem 1rem; border-left: 4px solid var(--accent);
             background: var(--surface); border-radius: 0 6px 6px 0; }
blockquote p { margin: .25rem 0; }
code { font-size: .9em; }
.topbar { display: flex; justify-content: space-between; align-items: center; gap: 1rem; flex-wrap: wrap; }
.topbar label { font-size: .85em; opacity: .8; }
select { font: inherit; font-size: .9em; padding: .4rem .6rem; border-radius: 8px;
         background: var(--surface); color: var(--fg); border: 1px solid var(--secondary); }
.kind { margin: 2.25rem 0 -.5rem; font-size: .8em; font-weight: 700; letter-spacing: .12em;
        text-transform: uppercase; color: var(--secondary); }
.device { margin: 1.5rem 0; }
.device h2 { margin-bottom: .5rem; }
main:has(.map) { max-width: 72rem; }
/* Table maps shrink to the page's width rather than run off it; --cols is the widest line. */
.map pre { overflow-x: auto; line-height: 1.3;
           font-size: min(1em, calc((min(100vw, 72rem) - 2.5rem) / (var(--cols) * .56))); }
.maker { font-weight: 400; opacity: .65; font-size: .8em; }
.device ul { list-style: none; padding: 0; margin: 0; }
.device li a { display: block; padding: .9rem 1rem; margin: .5rem 0; border-radius: 10px;
                   background: var(--surface); text-decoration: none; font-weight: 600; }
"""

SERVICE_WORKER = """\
// Network first so edits show up when online; cache fallback for offline use.
const CACHE = "synth-workflows-%(version)s";
const FILES = %(files)s;
self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(FILES)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", (e) => {
  e.waitUntil(caches.keys().then((keys) =>
    Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k)))
  ).then(() => self.clients.claim()));
});
self.addEventListener("fetch", (e) => {
  if (e.request.method !== "GET") return;
  e.respondWith(
    fetch(e.request)
      .then((res) => { const copy = res.clone(); caches.open(CACHE).then((c) => c.put(e.request, copy)); return res; })
      .catch(() => caches.match(e.request, { ignoreSearch: true }))
  );
});
"""

MANIFEST = {
    "name": "Synth Workflows",
    "short_name": "Workflows",
    "start_url": "./",
    "scope": "./",
    "display": "standalone",
    "background_color": "#ffffff",
    "theme_color": "#e8590c",
}


def build(devices_root: Path, out: Path) -> Path:
    """Render every enabled device's workflows into ``out``. Returns ``out``."""
    catalog = load_catalog(devices_root)
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    genres = load_genre_index(devices_root, catalog, with_book=False)
    terms = load_glossary(devices_root.parent / "GLOSSARY.md")
    pages = ["./", "index.html"]
    (out / "index.html").write_text(_index(catalog, genres, bool(terms)), encoding="utf-8")
    if terms:
        back = '<nav class="back"><a href="index.html">‹ All workflows</a></nav>'
        body = f'<h1>Glossary</h1><div class="glossary">{glossary_html(terms)}</div>'
        (out / "glossary.html").write_text(_page("Glossary", back + body, prefix=""), encoding="utf-8")
        pages.append("glossary.html")
    if genres:
        (out / "genres").mkdir()
    for genre in genres:
        rel = f"genres/{genre.slug}.html"
        body = _md.render(genre.markdown(lambda i, w: f"../{i}/{w}.html"))
        back = '<nav class="back"><a href="../index.html#genres">‹ All genres</a></nav>'
        (out / rel).write_text(_page(f"{genre.name} · Genres", back + body, prefix="../"), encoding="utf-8")
        pages.append(rel)
    for device in catalog:
        (out / device.slug).mkdir()
        for workflow in device.workflows:
            rel = f"{device.slug}/{workflow.slug}.html"
            body = _md.render(link_terms(workflow.markdown, terms, lambda t: f"../glossary.html#{t}"))
            if device.kind == "table":
                cols = max(map(len, "".join(workflow.markdown.split("```")[1::2]).splitlines()))
                body = f'<div class="map" style="--cols: {cols}">{body}</div>'
            title = f"{workflow.title} · {device.name}"
            back = f'<nav class="back"><a href="../index.html">‹ All workflows</a> · {html.escape(device.name)}</nav>'
            (out / rel).write_text(_page(title, back + body, prefix="../"), encoding="utf-8")
            pages.append(rel)

    (out / "style.css").write_text(STYLE + theme_css(load_themes()), encoding="utf-8")
    (out / "manifest.webmanifest").write_text(json.dumps(MANIFEST, indent=2), encoding="utf-8")
    pages += ["style.css", "manifest.webmanifest"]

    version = hashlib.sha256(
        "".join((out / p).read_text(encoding="utf-8") for p in pages[1:]).encode()
    ).hexdigest()[:12]
    (out / "sw.js").write_text(
        SERVICE_WORKER % {"version": version, "files": json.dumps(pages)}, encoding="utf-8"
    )
    (out / ".nojekyll").write_text("", encoding="utf-8")
    return out


def _index(catalog: list[Device], genres: list[Match], glossary: bool = False) -> str:
    options = "".join(
        f'<option value="{t.slug}">{html.escape(t.name)}</option>' for t in load_themes()
    )
    picker = (
        '<label>Theme <select id="theme" onchange="setTheme(this.value)">'
        f"{options}</select></label>"
    )
    parts = [f'<div class="topbar"><h1>Synth Workflows</h1>{picker}</div>']
    for label, devices in group_by_kind(catalog):
        if label:
            parts.append(f'<p class="kind">{html.escape(label)}</p>')
        for device in devices:
            parts.append(_device_card(device))
    if genres:
        parts.append(_genre_list(genres))
    if glossary:
        parts.append('<p class="download"><a href="glossary.html">Glossary of terms</a></p>')
    parts.append(
        '<p class="download"><a href="synth-workflows.pdf">Download the PDF for reMarkable</a></p>'
    )
    return _page("Synth Workflows", "".join(parts), prefix="")


def _genre_list(genres: list[Match]) -> str:
    """Genres with a filter box. Like the TUI, a query matches the start of a word."""
    items = "".join(
        f'<li data-names="{html.escape("|".join(n.casefold() for n in (g.name, *g.aliases)))}">'
        f'<a href="genres/{g.slug}.html">{html.escape(g.name)} '
        f'<span class="maker">{html.escape(g.summary)}</span></a></li>'
        for g in genres
    )
    script = (
        "function filterGenres(q){q=q.trim().toLowerCase();"
        "document.querySelectorAll('#genres li').forEach(li=>{"
        "const re=new RegExp('(^|[\\\\s(/-])'+q.replace(/[.*+?^${}()|[\\]\\\\]/g,'\\\\$&'));"
        "const ok=!q||li.dataset.names.split('|').some(n=>re.test(n));"
        "li.hidden=!ok;});}"
    )
    return (
        '<section class="device" id="genres"><h2>Genres</h2>'
        '<input id="genre-filter" type="search" placeholder="Filter: ska, 9/8, surf…" '
        'oninput="filterGenres(this.value)" autocomplete="off">'
        f"<ul>{items}</ul><script>{script}</script></section>"
    )


def _device_card(device: Device) -> str:
    items = "".join(
        f'<li><a href="{device.slug}/{w.slug}.html">{html.escape(w.title)}</a></li>'
        for w in device.workflows
    )
    return (
        f'<section class="device"><h2>{html.escape(device.name)} '
        f'<span class="maker">{html.escape(device.maker)}</span></h2><ul>{items}</ul></section>'
    )


def _page(title: str, body: str, prefix: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="theme-color" content="#e8590c">
<title>{html.escape(title)}</title>
<script>{_theme_boot()}</script>
<link rel="stylesheet" href="{prefix}style.css">
<link rel="manifest" href="{prefix}manifest.webmanifest">
</head>
<body>
<main>
{body}
</main>
<script>if ("serviceWorker" in navigator) navigator.serviceWorker.register("{prefix}sw.js");</script>
</body>
</html>
"""


def _theme_boot() -> str:
    """Apply the saved theme before first paint, so pages never flash the wrong colours."""
    boxy = {t.slug: t.boxy for t in load_themes()}
    return (
        f"const THEMES={json.dumps(boxy)};"
        "function setTheme(t){if(!(t in THEMES))t=" + json.dumps(DEFAULT_THEME) + ";"
        "const d=document.documentElement;d.dataset.theme=t;d.dataset.boxy=THEMES[t];"
        "try{localStorage.setItem('theme',t)}catch(e){}"
        "const s=document.getElementById('theme');if(s)s.value=t;}"
        "setTheme(localStorage.getItem('theme'));"
        "addEventListener('DOMContentLoaded',()=>setTheme(document.documentElement.dataset.theme));"
    )
