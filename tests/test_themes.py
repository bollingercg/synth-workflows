from synth_workflows.app import WorkflowsApp
from synth_workflows.catalog import default_root
from synth_workflows.themes import DEFAULT_THEME, load_themes, theme_css, to_textual


def test_ten_themes_with_sound_system_first():
    themes = load_themes()
    assert len(themes) == 10
    assert themes[0].slug == DEFAULT_THEME == "sound-system"
    assert {t.name for t in themes} >= {"2-Tone", "Oxblood", "E-ink Paper", "Terminal"}


def test_every_theme_converts_to_textual():
    for theme in load_themes():
        assert to_textual(theme).name == theme.slug


def test_css_has_a_block_per_theme_and_boxy_rules():
    css = theme_css(load_themes())
    for theme in load_themes():
        assert f'[data-theme="{theme.slug}"]' in css
    assert '[data-boxy="true"]' in css


async def test_tui_defaults_to_sound_system_and_cycles_and_remembers():
    app = WorkflowsApp(default_root())
    async with app.run_test() as pilot:
        assert app.theme == "sound-system"
        assert set(app.available_themes) == {t.slug for t in load_themes()}
        await pilot.press("t")
        assert app.theme == "two-tone"

    app = WorkflowsApp(default_root())
    async with app.run_test():
        assert app.theme == "two-tone"


async def test_boxy_theme_sets_class():
    app = WorkflowsApp(default_root())
    async with app.run_test() as pilot:
        app.theme = "oxblood"
        await pilot.pause()
        assert app.has_class("-boxy")
        app.theme = "terminal"
        await pilot.pause()
        assert not app.has_class("-boxy")
