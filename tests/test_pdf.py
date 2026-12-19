from pypdf import PdfReader

from synth_workflows.catalog import default_root, load_catalog
from synth_workflows.pdf import PAGE_SIZE_MM, build_pdf


def outline_titles(items, depth=0):
    for item in items:
        if isinstance(item, list):
            yield from outline_titles(item, depth + 1)
        else:
            yield depth, item.title


def test_pdf_has_contents_links_bookmarks_and_paper_pro_pages(tmp_path):
    out = build_pdf(default_root(), tmp_path / "w.pdf", theme="two-tone")
    reader = PdfReader(out)

    # Page size matches the Paper Pro screen (3:4), in points.
    box = reader.pages[0].mediabox
    w_mm, h_mm = float(box.width) / 72 * 25.4, float(box.height) / 72 * 25.4
    assert abs(w_mm - PAGE_SIZE_MM[0]) < 0.5 and abs(h_mm - PAGE_SIZE_MM[1]) < 0.5

    # Contents links (which may span pages) reach every workflow, all internal.
    links = [a.get_object() for page in reader.pages for a in page.get("/Annots", [])]
    dests = {str(a["/Dest"]) for a in links if "/Dest" in a}
    expected = {f"{i.slug}--{w.slug}" for i in load_catalog(default_root()) for w in i.workflows}
    assert {d for d in dests if d not in ("contents", "genres", "glossary") and not d.startswith("term-")} == expected
    assert "genres" in dests  # contents links to the genre index
    assert "glossary" in dests  # contents links to the glossary
    assert "term-trig" in dests  # workflow pages link terms to it
    assert not any("/URI" in a.get("/A", {}) for a in links)

    titles = list(outline_titles(reader.outline))
    assert (0, "EP-40 Riddim") in titles
    assert (1, "Make a 4-bar ska song") in titles

    # Every workflow page has a link back to the contents.
    for page in reader.pages[1:]:
        dests = {str(a.get_object().get("/Dest")) for a in page.get("/Annots", [])}
        assert "contents" in dests


def test_unknown_theme_falls_back_to_default(tmp_path):
    assert build_pdf(default_root(), tmp_path / "w.pdf", theme="nope").exists()


def test_horizontal_lines_taper_from_five_times_to_nothing_two_thirds_down():
    import re
    from urllib.parse import unquote

    from synth_workflows.pdf import _watermark
    from synth_workflows.themes import load_themes

    theme = next(t for t in load_themes() if t.slug == "sound-system")
    svg = unquote(_watermark(theme).removeprefix("data:image/svg+xml,"))
    rects = [(float(y), float(h)) for y, h in re.findall(r'<rect y="([\d.]+)" width="[\d.]+" height="([\d.]+)"', svg)]
    page_h = PAGE_SIZE_MM[1] / 25.4 * 96  # the SVG is drawn in CSS pixels

    assert rects, "stripes become full-page lines"
    first_y, first_h = rects[0]
    assert abs(first_h - 5 * 1.2 * (1 - first_y / (page_h * 2 / 3))) < 0.01  # 5x the old 1.2px line at the top
    heights = [h for _, h in rects]
    assert heights == sorted(heights, reverse=True)  # thinning all the way down
    assert all(y < page_h * 2 / 3 for y, _ in rects)  # nothing below two-thirds
