import pytest

from synth_workflows.catalog import load_catalog
from synth_workflows.site import build
from synth_workflows.table import Table, TableError, draw, load_table

NAMES = {"octatrack-mk2": "Octatrack MKII", "digitakt": "Digitakt", "triode": "triode"}


def test_devices_sit_in_rows_and_arms_reach_the_back():
    table = Table((("Digitakt", "Octatrack MKII", "Digitone"), ("KeyStep 32",)), frozenset({"Digitakt", "Digitone"}))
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
        "|              +------------+               |",
        "|              | KeyStep 32 |               |",
        "|              +------------+               |",
        "+-------------- you stand here -------------+",
    ]


def test_wide_rows_gaps_and_arms_behind_other_devices_keep_square_edges():
    table = Table((("Digitakt", "", "Digitone"), ("Octatrack MKII",), tuple("ABCDEFGHIJKLM"), ("On arm", "", "")),
                  frozenset({"On arm"}))
    out = draw(table)

    assert out.isascii()
    assert len({len(line) for line in out.splitlines()}) == 1
    for name in ("| Digitakt |", "| Digitone |", "| Octatrack |", "| On arm |", *(f"| {c} |" for c in "ABCDEFGHIJKLM")):
        assert name in out  # nothing is drawn over


@pytest.mark.parametrize(
    "text, message",
    [
        ('rows = [["digitackt"]]', "digitackt"),
        ('rows = [["digitakt"], ["digitakt"]]', "Digitakt is on the table twice"),
        ("rows = []", "rows"),
        ('rows = ["digitakt"]', "rows"),
        ("", "rows"),
        ('rows = [["digitakt"]]\narms = ["triode"]', "on an arm but not in rows: triode"),
    ],
)
def test_bad_files_fail_saying_why(tmp_path, text, message):
    path = tmp_path / "table.toml"
    path.write_text(text)
    with pytest.raises(TableError, match=message):
        load_table(path, NAMES)


def test_slugs_and_free_text_load(tmp_path):
    path = tmp_path / "table.toml"
    path.write_text('rows = [["triode", ""], ["Focusrite Scarlett"]]\narms = ["triode"]')
    assert load_table(path, NAMES) == Table((("triode", ""), ("Focusrite Scarlett",)), frozenset({"triode"}))


def test_site_has_the_layout_and_lists_unplaced_hardware(tmp_path):
    root = tmp_path / "instruments"
    for slug, extra in [("box", ""), ("synth", ""), ("app", 'kind = "software"\n')]:
        (root / slug).mkdir(parents=True)
        (root / slug / "instrument.toml").write_text(f'name = "{slug.title()}"\n{extra}')
    assert all(d.kind != "table" for d in load_catalog(root))  # no file, no page
    (tmp_path / "table.toml").write_text('rows = [["box"]]')

    out = build(root, tmp_path / "site")

    assert 'href="table/layout.html"' in (out / "index.html").read_text()
    assert "table/layout.html" in (out / "sw.js").read_text()
    page = (out / "table" / "layout.html").read_text()
    assert "| Box |" in page
    assert "<li>Synth</li>" in page and "App</li>" not in page
