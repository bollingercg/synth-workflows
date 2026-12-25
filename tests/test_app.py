from pathlib import Path

from textual.containers import VerticalScroll
from textual.widgets import Markdown, Tree

from synth_workflows.app import WorkflowsApp

INSTRUMENTS = Path(__file__).resolve().parents[1] / "instruments"


async def test_tree_lists_devices_and_shows_workflow():
    app = WorkflowsApp(INSTRUMENTS)
    async with app.run_test() as pilot:
        tree = app.query_one(Tree)
        groups = [str(node.label) for node in tree.root.children]
        assert groups == ["Instruments", "MIDI controllers", "Software", "Grooves", "Routings", "Table", "Glossary"]
        names = [str(node.label) for node in tree.root.children[0].children]
        assert names[0].startswith("EP-40 Riddim")
        assert names[1].startswith("Digitakt")

        await pilot.pause()
        doc = app.query_one("#doc", Markdown)
        assert "Find a clear bank" in doc.source  # opens on the first workflow

        await pilot.press("down")
        await pilot.pause()
        assert "Make a 4-bar ska song" in doc.source


async def test_g_looks_up_a_genre_and_its_links_open_workflows():
    app = WorkflowsApp(INSTRUMENTS)
    async with app.run_test() as pilot:
        await pilot.press("g")
        await pilot.pause()
        await pilot.press(*"2 tone")
        await pilot.pause()
        await pilot.press("enter")
        await pilot.pause()

        doc = app.query_one("#doc", Markdown)
        assert doc.source.startswith("# Ska")
        assert "Make a 4-bar ska song" in doc.source

        doc.post_message(Markdown.LinkClicked(doc, "wf:digitakt/02-ska-4-bar"))
        await pilot.pause()
        assert "Each Digitakt step" in doc.source


async def test_terms_link_to_their_definitions_and_the_glossary():
    app = WorkflowsApp(INSTRUMENTS)
    async with app.run_test() as pilot:
        await pilot.pause()
        await pilot.press("down")  # EP-40 ska song
        await pilot.pause()
        doc = app.query_one("#doc", Markdown)
        assert "](term:skank)" in doc.source

        doc.post_message(Markdown.LinkClicked(doc, "term:skank"))
        await pilot.pause()
        assert doc.source.startswith("# Skank")

        doc.post_message(Markdown.LinkClicked(doc, "glossary:"))
        await pilot.pause()
        assert doc.source.startswith("# Glossary")
        assert "**Trig**:" in doc.source


async def test_l_shows_the_table_and_p_its_ports_uncut_on_a_50_column_screen():
    app = WorkflowsApp(INSTRUMENTS)
    async with app.run_test(size=(50, 30)) as pilot:
        await pilot.press("l")
        await pilot.pause()

        def maps_fit() -> bool:
            fences = app.screen.query("MarkdownFence")
            return bool(fences) and all(f.max_scroll_x == 0 for f in fences)

        doc = app.screen.query_one(Markdown)
        assert doc.source.startswith("# Table layout") and maps_fit()

        await pilot.press("p")
        await pilot.pause()
        assert doc.source.startswith("# Table ports") and "you stand here" not in doc.source and maps_fit()

        await pilot.resize_terminal(110, 30)
        await pilot.pause()
        assert "you stand here" in doc.source and maps_fit()

        await pilot.press("p")
        await pilot.pause()
        assert doc.source.startswith("# Table layout")

        await pilot.press("l")
        await pilot.pause()
        assert app.query_one("#nav", Tree).has_focus


async def test_the_wall_list_opens_the_table_maps_unwrapped_on_a_7_inch_screen():
    app = WorkflowsApp(INSTRUMENTS, wall=True)
    async with app.run_test(size=(50, 14)) as pilot:
        ports = next(w for d in app.catalog if d.kind == "table" for w in d.workflows if w.slug == "ports")
        app.open_workflow(ports)
        await pilot.pause()

        doc = app.screen.query_one(Markdown)
        assert doc.source.startswith("# Table ports")
        for fence in app.screen.query("MarkdownFence"):
            lines = fence.code.rstrip().splitlines()
            assert fence.max_scroll_x == 0 and fence.size.height == len(lines)

        await pilot.press("space")
        await pilot.pause()
        assert app.screen.query_one(VerticalScroll).scroll_offset.y > 0
