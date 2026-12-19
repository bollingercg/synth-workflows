from pathlib import Path

from synth_workflows.catalog import load_catalog
from synth_workflows.genres import build_index, load_genres, parse_book_index, search

GENRES = """\
[[genre]]
name = "Ska"
aliases = ["2 Tone"]
grooves = ["ska"]
workflows = "ska"
book = ["Ska"]
"""

BOOK = """\
            Quick Reference
   When you need to find a groove in a hurry!

Abakwa (6/8) . . . . . . . . . . . 13             Ska . . . . . . . . . . . . 62
Skank Shuffle . . . . . . . . . 99
"""


def write(folder: Path, name: str, text: str) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    (folder / name).write_text(text)


def catalog(tmp_path):
    write(tmp_path / "grooves", "ska.toml", 'name = "Ska"\n[lanes]\nkick = "x..............."\n')
    for slug, name in [("box", "Box"), ("synth", "Synth")]:
        write(tmp_path / "instruments" / slug, "instrument.toml", f'name = "{name}"\n')
        write(tmp_path / "instruments" / slug, "02-ska-4-bar.md", "# Make a ska song\n")
        write(tmp_path / "instruments" / slug, "01-clear.md", "# Clear the skate park\n")
    write(tmp_path, "genres.toml", GENRES)
    return load_catalog(tmp_path / "instruments"), load_genres(tmp_path / "genres.toml")


def test_book_index_reads_both_columns():
    assert parse_book_index(BOOK) == {"Abakwa (6/8)": 13, "Ska": 62, "Skank Shuffle": 99}


def test_genre_links_its_grooves_and_matching_workflows(tmp_path):
    cat, genres = catalog(tmp_path)
    index = build_index(genres, cat, book={"Ska": 62, "Abakwa (6/8)": 13})

    ska = index[0]
    assert ska.name == "Ska" and ska.page == 62
    assert ska.grooves == [("ska", "Ska")]
    assert [(w.instrument, w.title) for w in ska.workflows] == [
        ("Box", "Make a ska song"),
        ("Synth", "Make a ska song"),
    ]  # "Clear the skate park" is not matched: keys match whole words of the file name


def test_book_styles_without_content_are_listed_after(tmp_path):
    cat, genres = catalog(tmp_path)
    index = build_index(genres, cat, book={"Ska": 62, "Abakwa (6/8)": 13})

    assert [(m.name, m.page, m.has_content) for m in index] == [
        ("Ska", 62, True),
        ("Abakwa (6/8)", 13, False),
    ]


def test_search_matches_names_and_aliases_ignoring_case(tmp_path):
    cat, genres = catalog(tmp_path)
    index = build_index(genres, cat, book={"Ska": 62, "Abakwa (6/8)": 13})

    assert [m.name for m in search(index, "2 tone")] == ["Ska"]
    assert [m.name for m in search(index, "AB")] == ["Abakwa (6/8)"]
    assert len(search(index, "")) == 2


def test_page_links_through_the_given_link_function(tmp_path):
    cat, genres = catalog(tmp_path)
    ska = build_index(genres, cat, book={"Ska": 62})[0]

    text = ska.markdown(lambda inst, wf: f"<{inst}/{wf}>")

    assert text.startswith("# Ska")
    assert "p. 62" in text
    assert "[Ska](<grooves/ska>)" in text
    assert "[Make a ska song](<box/02-ska-4-bar>)" in text


def test_search_matches_from_the_start_of_a_word(tmp_path):
    cat, genres = catalog(tmp_path)
    index = build_index(genres, cat, book={"Ska": 62, "Skank Shuffle": 99})

    assert [m.name for m in search(index, "sh")] == ["Skank Shuffle"]  # not "Ska" via nothing
    assert [m.name for m in search(index, "tone")] == ["Ska"]  # word inside "2 Tone"
    assert search(index, "kan") == []  # mid-word doesn't count
