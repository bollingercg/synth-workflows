from pathlib import Path

from textual.widgets import Markdown, Static, Tree

from synth_workflows.app import WorkflowsApp
from synth_workflows.stepview import LinkPicker, Reader, StepView

INSTRUMENTS = Path(__file__).resolve().parents[1] / "instruments"
SEVEN_INCH = (50, 14)  # large type on a 7-inch screen, read from 2 feet


def workflow(app, device, slug):
    return next(w for d in app.catalog if d.slug == device for w in d.workflows if w.slug == slug)


def body(app):
    return app.screen.query_one(Markdown).source


def count(app):
    return str(app.screen.query_one("#count", Static).content)


async def test_wall_mode_goes_from_the_list_to_a_step_with_keys_alone():
    app = WorkflowsApp(INSTRUMENTS, wall=True)
    async with app.run_test(size=SEVEN_INCH) as pilot:
        assert not app.query_one("#page").display
        assert app.query_one("#nav", Tree).size.width >= SEVEN_INCH[0] - 2

        await pilot.press("enter", "down", "down", "enter")  # open EP-40 Riddim, its ska song
        await pilot.pause()
        assert isinstance(app.screen, StepView)
        assert app.screen.where == "EP-40 Riddim: Make a 4-bar ska song"

        await pilot.press("escape")
        await pilot.pause()
        assert app.query_one("#nav", Tree).has_focus


async def test_space_and_backspace_move_between_steps():
    app = WorkflowsApp(INSTRUMENTS, wall=True)
    async with app.run_test(size=(100, 40)) as pilot:
        app.open_workflow(workflow(app, "digitakt", "02-ska-4-bar"))
        await pilot.pause()
        while not count(app).startswith("Step"):
            await pilot.press("space")
        assert count(app) == "Step 1 of 3"
        assert "[TEMPO]" in body(app)

        await pilot.press("space")
        assert count(app) == "Step 2 of 3"
        await pilot.press("backspace")
        assert count(app) == "Step 1 of 3"


async def test_space_scrolls_a_tall_card_before_moving_on():
    app = WorkflowsApp(INSTRUMENTS, wall=True)
    async with app.run_test(size=SEVEN_INCH) as pilot:
        app.open_workflow(workflow(app, "digitakt", "02-ska-4-bar"))
        await pilot.pause()
        page = app.screen.query_one("#card")
        assert page.max_scroll_y > 0
        await pilot.press("space")
        await pilot.pause()
        assert app.screen.index == 0
        assert page.scroll_offset.y > 0


async def test_d_shows_the_drums_and_returns_to_the_same_step():
    app = WorkflowsApp(INSTRUMENTS, wall=True)
    async with app.run_test(size=(100, 40)) as pilot:
        app.open_workflow(workflow(app, "digitakt", "02-ska-4-bar"))
        await pilot.pause()
        await pilot.press(*["space"] * 8)
        step = body(app)

        await pilot.press("d")
        assert count(app) == "Drums (b plays)"
        assert "●" in body(app)
        await pilot.press("d")
        assert body(app) == step


async def test_wiring_too_wide_for_the_screen_is_shown_as_a_list():
    for width, drawn in ((50, False), (100, True)):
        app = WorkflowsApp(INSTRUMENTS, wall=True)
        async with app.run_test(size=(width, 30)) as pilot:
            app.open_workflow(workflow(app, "routings", "usb-rig"))
            await pilot.pause()
            assert ("─▶" in body(app)) is drawn
            assert " → " in body(app) or drawn


async def test_o_follows_a_term_and_escape_returns_to_the_step():
    app = WorkflowsApp(INSTRUMENTS, wall=True)
    async with app.run_test(size=SEVEN_INCH) as pilot:
        app.open_workflow(workflow(app, "digitakt", "02-ska-4-bar"))
        await pilot.pause()
        steps = app.screen
        await pilot.press("o")
        await pilot.pause()
        assert isinstance(app.screen, LinkPicker)
        await pilot.press("enter")
        await pilot.pause()
        assert isinstance(app.screen, Reader)
        await pilot.press("escape")
        await pilot.pause()
        assert app.screen is steps


async def test_genre_results_open_full_screen_on_the_wall():
    app = WorkflowsApp(INSTRUMENTS, wall=True)
    async with app.run_test(size=SEVEN_INCH) as pilot:
        await pilot.press("g", *"ska", "enter")
        await pilot.pause()
        assert isinstance(app.screen, Reader)
        await pilot.press("o", "down", "enter")  # the first workflow, after the groove
        await pilot.pause()
        assert isinstance(app.screen, StepView)
        assert "ska" in app.screen.where


async def test_desk_layout_reaches_links_steps_and_back_by_key():
    app = WorkflowsApp(INSTRUMENTS)
    async with app.run_test(size=(120, 40)) as pilot:
        await pilot.press("down")  # EP-40 ska song
        await pilot.pause()
        doc = app.query_one("#doc", Markdown)
        page = doc.source
        await pilot.press("o", "enter")
        await pilot.pause()
        assert doc.source != page
        await pilot.press("backspace")
        await pilot.pause()
        assert doc.source == page

        await pilot.press("s")
        await pilot.pause()
        assert isinstance(app.screen, StepView)
