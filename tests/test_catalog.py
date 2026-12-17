from pathlib import Path

from synth_workflows.catalog import load_catalog


def make_instrument(root: Path, slug: str, toml: str, workflows: dict[str, str]) -> None:
    folder = root / slug
    folder.mkdir(parents=True)
    (folder / "instrument.toml").write_text(toml)
    for name, body in workflows.items():
        (folder / name).write_text(body)


def test_enabled_instruments_load_in_order_with_workflows(tmp_path):
    make_instrument(
        tmp_path,
        "zeta",
        'name = "Zeta"\nmaker = "Acme"\norder = 1\n',
        {"02-second.md": "# Second\nbody", "01-first.md": "# First\nbody"},
    )
    make_instrument(tmp_path, "alpha", 'name = "Alpha"\nmaker = "Acme"\norder = 2\n', {})

    catalog = load_catalog(tmp_path)

    assert [i.slug for i in catalog] == ["zeta", "alpha"]
    assert [w.title for w in catalog[0].workflows] == ["First", "Second"]
    assert catalog[0].workflows[0].slug == "01-first"
    assert catalog[0].workflows[0].markdown.startswith("# First")


def test_disabled_instrument_is_hidden(tmp_path):
    make_instrument(tmp_path, "off", 'name = "Off"\nmaker = "Acme"\nenabled = false\n', {})
    make_instrument(tmp_path, "on", 'name = "On"\nmaker = "Acme"\n', {})

    assert [i.slug for i in load_catalog(tmp_path)] == ["on"]


def test_folder_without_instrument_toml_is_ignored(tmp_path):
    (tmp_path / "scratch").mkdir()
    assert load_catalog(tmp_path) == []


def test_workflow_without_heading_uses_filename(tmp_path):
    make_instrument(tmp_path, "x", 'name = "X"\nmaker = "Acme"\n', {"03-make-a-beat.md": "no heading"})
    assert load_catalog(tmp_path)[0].workflows[0].title == "Make a beat"


def test_group_by_kind_orders_groups_and_hides_single_group(tmp_path):
    from synth_workflows.catalog import group_by_kind

    make_instrument(tmp_path, "app", 'name = "App"\nmaker = "A"\nkind = "software"\n', {})
    make_instrument(tmp_path, "keys", 'name = "Keys"\nmaker = "A"\nkind = "controller"\n', {})
    make_instrument(tmp_path, "box", 'name = "Box"\nmaker = "A"\n', {})  # kind defaults to instrument

    groups = group_by_kind(load_catalog(tmp_path))
    assert [(label, [i.slug for i in items]) for label, items in groups] == [
        ("Instruments", ["box"]),
        ("MIDI controllers", ["keys"]),
        ("Software", ["app"]),
    ]

    only_one_kind = [i for i in load_catalog(tmp_path) if i.kind == "instrument"]
    assert group_by_kind(only_one_kind) == [(None, only_one_kind)]
