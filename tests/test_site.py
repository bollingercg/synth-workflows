from pathlib import Path

from synth_workflows.site import build


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def test_build_writes_index_pages_and_offline_cache(tmp_path):
    src = tmp_path / "instruments"
    write(src / "box" / "instrument.toml", 'name = "Box"\nmaker = "Acme"\n')
    write(src / "box" / "01-start.md", "# Start here\n\n| a | b |\n|---|---|\n| 1 | 2 |\n")
    write(src / "hidden" / "instrument.toml", 'name = "Hidden"\nmaker = "Acme"\nenabled = false\n')
    write(src / "hidden" / "01-x.md", "# X\n")

    out = build(src, tmp_path / "site")

    index = (out / "index.html").read_text()
    assert 'href="box/01-start.html"' in index
    assert "Hidden" not in index
    assert 'href="synth-workflows.pdf"' in index

    page = (out / "box" / "01-start.html").read_text()
    assert "<h1>Start here</h1>" in page
    assert "<table>" in page  # tables render, same as the TUI
    assert 'href="../style.css"' in page  # relative links work under a GitHub Pages subpath

    assert not (out / "hidden").exists()
    sw = (out / "sw.js").read_text()
    assert '"box/01-start.html"' in sw
    assert (out / "manifest.webmanifest").exists()


def test_rebuild_removes_stale_pages(tmp_path):
    src = tmp_path / "instruments"
    write(src / "box" / "instrument.toml", 'name = "Box"\nmaker = "Acme"\n')
    out = tmp_path / "site"
    write(out / "gone" / "old.html", "stale")

    build(src, out)

    assert not (out / "gone").exists()


def test_site_offers_every_theme_with_sound_system_default(tmp_path):
    from synth_workflows.themes import load_themes

    src = tmp_path / "instruments"
    write(src / "box" / "instrument.toml", 'name = "Box"\nmaker = "Acme"\n')
    write(src / "box" / "01-start.md", "# Start\n")
    out = build(src, tmp_path / "site")

    index = (out / "index.html").read_text()
    assert index.count("<option ") == len(load_themes())
    page = (out / "box" / "01-start.html").read_text()
    assert '"sound-system"' in page  # default applied before first paint
    css = (out / "style.css").read_text()
    assert '[data-theme="oxblood"]' in css


def test_genres_get_a_filterable_list_and_pages_without_book_pages(tmp_path):
    src = tmp_path / "instruments"
    write(src / "box" / "instrument.toml", 'name = "Box"\n')
    write(src / "box" / "02-ska-4-bar.md", "# Make a ska song\n")
    write(tmp_path / "genres.toml", '[[genre]]\nname = "Ska"\naliases = ["2 Tone"]\nworkflows = "ska"\nbook = ["Ska"]\n')

    out = build(src, tmp_path / "site")

    index = (out / "index.html").read_text()
    assert 'id="genre-filter"' in index
    assert 'href="genres/ska.html"' in index
    assert 'data-names="ska|2 tone"' in index
    page = (out / "genres" / "ska.html").read_text()
    assert 'href="../box/02-ska-4-bar.html"' in page
    assert "p. " not in page  # the book's index never reaches the public site
    assert '"genres/ska.html"' in (out / "sw.js").read_text()


def test_glossary_page_and_term_links(tmp_path):
    src = tmp_path / "instruments"
    write(src / "box" / "instrument.toml", 'name = "Box"\n')
    write(src / "box" / "01-start.md", "# Start\n\nPlace a trig, then another trig.\n")
    write(tmp_path / "GLOSSARY.md", "# Demo\n\n## Sequencers\n\n**Trig**:\nA step that holds a note.\n_Avoid_: hit\n")

    out = build(src, tmp_path / "site")

    page = (out / "box" / "01-start.html").read_text()
    assert page.count('href="../glossary.html#trig"') == 1
    glossary = (out / "glossary.html").read_text()
    assert 'id="trig"' in glossary and "A step that holds a note." in glossary and "hit" in glossary
    assert 'href="glossary.html"' in (out / "index.html").read_text()
    assert '"glossary.html"' in (out / "sw.js").read_text()
