import pytest

from synth_workflows.catalog import load_catalog
from synth_workflows.site import build
from synth_workflows.routings import Connection
from synth_workflows.table import Layout, Table, TableError, draw, load_table, ports_page

NAMES = {"octatrack-mk2": "Octatrack MKII", "digitakt": "Digitakt", "triode": "triode"}


def test_devices_sit_in_rows_and_arms_reach_the_back():
    table = Layout((("Digitakt", "Octatrack MKII", "Digitone"), ("KeyStep 32",)), frozenset({"Digitakt", "Digitone"}))
    assert draw(table).splitlines() == [
        "+------------------- back ------------------+",
        "|     (o)                          (o)      |",
        "|      ||                           ||      |",
        "|      ||                           ||      |",
        "| +----------+  +-----------+  +----------+ |",
        "| | Digitakt |  | Octatrack |  | Digitone | |",
        "| +----------+  |    MKII   |  +----------+ |",
        "|               +-----------+               |",
        "|                                           |",
        "|                +---------+                |",
        "|                | KeyStep |                |",
        "|                |    32   |                |",
        "|                +---------+                |",
        "+-------------- you stand here -------------+",
    ]


def test_wide_rows_gaps_and_arms_behind_other_devices_keep_square_edges():
    table = Layout((("Digitakt", "", "Digitone"), ("Octatrack MKII",), tuple("ABCDEFGHIJKLM"), ("On arm", "", "")),
                   frozenset({"On arm"}))
    out = draw(table)

    assert out.isascii()
    assert len({len(line) for line in out.splitlines()}) == 1
    for name in ("| Digitakt |", "| Digitone |", "| Octatrack |", "| On arm |", *(f"| {c} |" for c in "ABCDEFGHIJKLM")):
        assert name in out  # nothing is drawn over


@pytest.mark.parametrize(
    "text, message",
    [
        ('rows = [["digitackt"]]', "Now: unknown device 'digitackt'"),
        ('rows = [["digitakt"], ["digitakt"]]', "Digitakt is on the table twice"),
        ("rows = []", "rows"),
        ('rows = ["digitakt"]', "rows"),
        ("", "rows"),
        ('rows = [["digitakt"]]\narms = ["triode"]', "on an arm but not in rows: triode"),
        ('rows = [["digitakt"]]\nroutings = ["nope"]', "unknown routing 'nope'"),
    ],
)
def test_bad_layouts_fail_saying_why(tmp_path, text, message):
    path = tmp_path / "table.toml"
    path.write_text(f'[[layout]]\nname = "Now"\n{text}')
    with pytest.raises(TableError, match=message):
        load_table(path, NAMES)


@pytest.mark.parametrize(
    "text, message",
    [
        ("", "at least one"),
        ('[[layout]]\nrows = [["digitakt"]]', "name"),
        ('off_table = ["digitakt"]\n[[layout]]\nname = "Now"\nrows = [["digitakt"]]', "Digitakt is in a layout and under off_table"),
    ],
)
def test_bad_files_fail_saying_why(tmp_path, text, message):
    path = tmp_path / "table.toml"
    path.write_text(text)
    with pytest.raises(TableError, match=message):
        load_table(path, NAMES)


def test_slugs_and_free_text_load(tmp_path):
    path = tmp_path / "table.toml"
    path.write_text('off_table = ["digitakt"]\n[[layout]]\nname = "Now"\nnote = "Hi"\n'
                    'rows = [["triode", ""], ["Focusrite Scarlett"]]\narms = ["triode"]')
    assert load_table(path, NAMES) == Table(
        (Layout((("triode", ""), ("Focusrite Scarlett",)), frozenset({"triode"}), "Now", "Hi"),),
        ("Digitakt",),
    )


def test_site_shows_every_layout_and_lists_unplaced_hardware(tmp_path):
    root = tmp_path / "instruments"
    for slug, extra in [("box", ""), ("synth", ""), ("shelved", ""), ("later", ""), ("app", 'kind = "software"\n')]:
        (root / slug).mkdir(parents=True)
        (root / slug / "instrument.toml").write_text(f'name = "{slug.title()}"\n{extra}')
    assert all(d.kind != "table" for d in load_catalog(root))  # no file, no page
    (tmp_path / "table.toml").write_text(
        'off_table = ["shelved"]\n[[layout]]\nname = "Now"\nrows = [["box"]]\n'
        '[[layout]]\nname = "Next"\nrows = [["box", "later"]]\n'
    )

    out = build(root, tmp_path / "site")

    assert 'href="table/layout.html"' in (out / "index.html").read_text()
    assert "table/layout.html" in (out / "sw.js").read_text()
    page = (out / "table" / "layout.html").read_text()
    assert page.index("<h2>Now</h2>") < page.index("<h2>Next</h2>") < page.index("| Later |")
    assert (out / "table" / "ports.html").exists()
    assert page.count("<li>") == 1 and "<li>Synth</li>" in page


def test_port_map_shows_both_ends_unused_ports_and_devices_off_the_map():
    wires = (
        Connection("Digitakt", "Main out", "Octatrack MKII", "Inputs A/B", "audio", ("audio",)),
        Connection("MIDI splitter", "Out", "Digitakt", "MIDI In", "din", ("clock",)),
    )
    table = Table((Layout((("Digitakt", "Octatrack MKII"),), name="Now", connections=wires),))
    ports = {"Digitakt": ["MIDI In", "MIDI Thru", "Main out"], "Octatrack MKII": ["Inputs A/B"]}

    wide, narrow = ports_page(table, ports), ports_page(table, ports, 40)

    for page in (wide, narrow):
        lines = [" ".join(line.split()) for line in page.splitlines()]
        text = "\n".join(lines)
        assert "| MIDI In < MIDI |" in text and "| MIDI Thru - |" in text  # wired, and unused
        assert "| Main out > Octatrack |" in text and "| Inputs A/B < Digitakt |" in text
        assert "+ MIDI splitter -" in text and "| Out > Digitakt |" in text
    assert "you stand here" in wide and "you stand here" not in narrow
    assert max(map(len, narrow.split("```")[1].splitlines())) <= 40
