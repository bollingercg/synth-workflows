from pathlib import Path

import pytest

from synth_workflows.routings import RoutingError, load_routings

NAMES = {"midinous": "Midinous", "monologue": "monologue", "keystep-32": "KeyStep 32"}

MIDINOUS = """\
name = "Midinous to the monologue"

[[connection]]
from = "midinous"
from_port = "Midinous Port"
to = "Computer"
to_port = "monologue"
cable = "virtual"
flows = ["notes"]

[[connection]]
from = "Computer"
to = "monologue"
cable = "usb"
channel = 1
flows = ["notes"]
"""


def write(folder: Path, name: str, text: str) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    (folder / name).write_text(text)


def test_routing_file_loads_with_device_names_and_default_ports(tmp_path):
    write(tmp_path, "midinous-to-monologue.toml", MIDINOUS)

    routing = load_routings(tmp_path, NAMES)["midinous-to-monologue"]

    assert routing.name == "Midinous to the monologue"
    first, second = routing.connections
    assert (first.source, first.source_port, first.target, first.target_port) == (
        "Midinous", "Midinous Port", "Computer", "monologue",
    )
    assert (second.source, second.target) == ("Computer", "monologue")
    assert (second.source_port, second.target_port) == ("USB", "USB")
    assert second.channel == 1 and second.flows == ("notes",)


def test_unknown_device_slug_fails_but_free_text_passes(tmp_path):
    write(tmp_path, "typo.toml", MIDINOUS.replace('from = "midinous"', 'from = "midinus"'))
    with pytest.raises(RoutingError, match="typo.*midinus"):
        load_routings(tmp_path, NAMES)


@pytest.mark.parametrize(
    "old, new, field",
    [
        ('cable = "usb"', 'cable = "firewire"', "cable"),
        ('flows = ["notes"]', 'flows = ["clok"]', "flows"),
        ("channel = 1", "channel = 17", "channel"),
        ('to = "monologue"', "", "to"),
        ('flows = ["notes"]', "", "flows"),
    ],
)
def test_bad_or_missing_values_fail_naming_the_field(tmp_path, old, new, field):
    head, sep, last = MIDINOUS.rpartition(old)  # change the last connection only
    write(tmp_path, "bad.toml", head + new + last)
    with pytest.raises(RoutingError, match=f"bad.*{field}"):
        load_routings(tmp_path, NAMES)


def test_chain_draws_as_a_tree_with_a_connection_list(tmp_path):
    write(tmp_path, "m.toml", MIDINOUS)

    out = load_routings(tmp_path, NAMES)["m"].diagram()

    assert out == (
        "```\n"
        "Midinous\n"
        "└─ Midinous Port → monologue · virtual · notes ─▶ Computer\n"
        "   └─ USB · ch 1 · notes ─▶ monologue\n"
        "```\n"
        "\n"
        "- Midinous → Computer: Midinous Port → monologue · virtual · notes\n"
        "- Computer → monologue: USB · ch 1 · notes"
    )


def conn(src: str, dst: str, cable: str, flows: str, extra: str = "") -> str:
    return f'[[connection]]\nfrom = "{src}"\nto = "{dst}"\ncable = "{cable}"\nflows = [{flows}]\n{extra}\n'


def tree(out: str) -> list[str]:
    return out.split("```")[1].strip("\n").splitlines()


def test_fan_out_marks_a_device_met_twice_as_see_above(tmp_path):
    write(tmp_path, "fan.toml", 'name = "Fan"\n'
          + conn("keystep-32", "Bitwig Studio", "usb", '"notes", "clock"')
          + conn("keystep-32", "monologue", "din", '"notes"', "channel = 1")
          + conn("Bitwig Studio", "monologue", "usb", '"cc"'))

    out = load_routings(tmp_path, NAMES)["fan"].diagram()

    assert tree(out) == [
        "KeyStep 32",
        "├─ USB · notes, clock ─▶ Bitwig Studio",
        "│  └─ USB · cc ─▶ monologue",
        "└─ MIDI Out → MIDI In · DIN · ch 1 · notes ─▶ monologue (see above)",
    ]
    assert out.count("\n- ") == 3


def test_loop_starts_at_the_first_connections_source(tmp_path):
    write(tmp_path, "loop.toml", 'name = "Loop"\n'
          + conn("Bitwig Studio", "keystep-32", "usb", '"clock"')
          + conn("keystep-32", "Bitwig Studio", "usb", '"notes"'))

    assert tree(load_routings(tmp_path, NAMES)["loop"].diagram()) == [
        "Bitwig Studio",
        "└─ USB · clock ─▶ KeyStep 32",
        "   └─ USB · notes ─▶ Bitwig Studio (see above)",
    ]


def test_catalog_expands_blocks_and_lists_routings_after_grooves(tmp_path):
    from synth_workflows.catalog import group_by_kind, load_catalog

    write(tmp_path / "grooves", "beat.toml", 'name = "Beat"\n[lanes]\nkick = "x..............."\n')
    write(tmp_path / "instruments" / "box", "instrument.toml", 'name = "Box"\n')
    write(tmp_path / "instruments" / "box", "01-song.md", "# Song\n\n```routing\nr\n```\n")
    write(tmp_path / "instruments" / "off", "instrument.toml", 'name = "Hidden Synth"\nenabled = false\n')
    write(tmp_path / "routings", "r.toml", 'name = "Box to hidden"\n' + conn("box", "off", "din", '"notes"'))

    catalog = load_catalog(tmp_path / "instruments")

    song = catalog[0].workflows[0].markdown
    assert "```routing" not in song
    assert "─▶ Hidden Synth" in song  # a disabled device still lends its name
    labels = [label for label, _ in group_by_kind(catalog)]
    assert labels[-2:] == ["Grooves", "Routings"]
    page = group_by_kind(catalog)[-1][1][0].workflows[0]
    assert page.title == "Box to hidden" and page.markdown.startswith("# Box to hidden")


def test_unknown_routing_block_fails_loudly(tmp_path):
    from synth_workflows.catalog import load_catalog

    write(tmp_path / "instruments" / "box", "instrument.toml", 'name = "Box"\n')
    write(tmp_path / "instruments" / "box", "01-song.md", "```routing\nnope\n```\n")
    with pytest.raises(RoutingError, match="nope"):
        load_catalog(tmp_path / "instruments")
