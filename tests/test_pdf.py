from pypdf import PdfReader

from synth_workflows.catalog import default_root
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

    # Contents page links reach every workflow, and only internal destinations.
    links = [a.get_object() for a in reader.pages[0].get("/Annots", [])]
    dests = {str(a["/Dest"]) for a in links if "/Dest" in a}
    assert {d for d in dests if d != "contents"} == {
        "ep-40-riddim--01-clear-bank", "ep-40-riddim--02-ska-4-bar",
        "digitakt--01-clear-bank", "digitakt--02-ska-4-bar",
    }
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
