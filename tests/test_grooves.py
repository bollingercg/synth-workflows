from pathlib import Path

import pytest

from synth_workflows.catalog import group_by_kind, load_catalog
from synth_workflows.grooves import GrooveError, expand, load_grooves

BEAT = """\
name = "Test beat"
bpm = "120-140"
notes = "A plain backbeat."
source = "Somewhere, p. 1"

[lanes]
hat   = "x.x.x.x.x.x.x.x."
snare = "....X.......X..."
kick  = "x.......x......."
"""


def write(folder: Path, name: str, text: str) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    (folder / name).write_text(text)


def test_groove_block_becomes_a_step_grid(tmp_path):
    write(tmp_path, "beat.toml", BEAT)
    grooves = load_grooves(tmp_path)

    out = expand("Before\n\n```groove\nbeat\n```\n\nAfter", grooves)

    lines = out.splitlines()
    assert lines[0] == "Before"
    assert lines[-1] == "After"
    assert "1 e & a  2 e & a  3 e & a  4 e & a" in out
    cells = lambda name: next(l for l in lines if l.startswith(name)).split()[1:]
    snare = cells("snare")
    assert len(snare) == 16
    assert snare[4] == "◉" and snare[12] == "◉" and snare[0] == "·"
    assert cells("hat")[:2] == ["●", "·"]
    width = max(len(l) for l in lines if l.startswith(("hat", "snare", "kick")))
    assert width <= 48  # fits a narrow TUI pane


def test_two_bar_lane_renders_one_table_per_bar(tmp_path):
    write(
        tmp_path,
        "toms.toml",
        'name = "Toms"\n[lanes]\ntom = "' + "X" * 16 + "x" * 16 + '"\n',
    )
    out = expand("```groove\ntoms\n```", load_grooves(tmp_path))

    assert sum(l.startswith("tom") for l in out.splitlines()) == 2
    assert "Bar 1" in out and "Bar 2" in out


def test_unknown_groove_fails_loudly(tmp_path):
    with pytest.raises(GrooveError, match="nope"):
        expand("```groove\nnope\n```", {})


def test_lane_with_bad_length_fails_loudly(tmp_path):
    write(tmp_path, "bad.toml", 'name = "Bad"\n[lanes]\nkick = "x..."\n')
    with pytest.raises(GrooveError, match="bad"):
        load_grooves(tmp_path)


def test_catalog_expands_blocks_and_lists_grooves_last(tmp_path):
    write(tmp_path / "grooves", "beat.toml", BEAT)
    write(tmp_path / "instruments" / "box", "instrument.toml", 'name = "Box"\n')
    write(tmp_path / "instruments" / "box", "01-song.md", "# Song\n\n```groove\nbeat\n```\n")

    catalog = load_catalog(tmp_path / "instruments")

    song = catalog[0].workflows[0].markdown
    assert "```groove" not in song and "◉" in song
    groups = group_by_kind(catalog)
    assert groups[-1][0] == "Grooves"
    page = groups[-1][1][0].workflows[0]
    assert page.title == "Test beat"
    assert "120-140" in page.markdown and "Somewhere, p. 1" in page.markdown


def test_odd_meter_groove_counts_its_groups(tmp_path):
    write(
        tmp_path,
        "nine.toml",
        'name = "Nine"\nstep = 8\ngroups = [2, 2, 2, 3]\n'
        '[lanes]\nhat = "XxXxXxXxx"\nkick = "x...x...."\n',
    )
    groove = load_grooves(tmp_path)["nine"]
    lines = groove.grid().splitlines()

    assert lines[1].split()[1:] == ["1", "&", "2", "&", "3", "&", "4", "&", "a"]
    assert "& a" in lines[1] and "&  4" in lines[1]  # a gap marks each group
    assert lines[2].split()[1:] == ["◉", "●", "◉", "●", "◉", "●", "◉", "●", "●"]
    assert "eighth note" in groove.page()


def test_lane_that_does_not_fill_the_groups_fails(tmp_path):
    write(tmp_path, "odd.toml", 'name = "Odd"\nstep = 8\ngroups = [2, 2, 2, 3]\n[lanes]\nhat = "xxxxxxxx"\n')
    with pytest.raises(GrooveError, match="9-step"):
        load_grooves(tmp_path)
