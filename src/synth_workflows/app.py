"""Terminal front end: device/workflow tree on the left, workflow on the right."""

from __future__ import annotations

from pathlib import Path

from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical, VerticalScroll
from textual.screen import ModalScreen
from textual.theme import Theme as TextualTheme
from textual.widgets import Footer, Header, Input, Markdown, OptionList, Tree
from textual.widgets.option_list import Option

from synth_workflows.catalog import Device, Workflow, group_by_kind, load_catalog
from synth_workflows.genres import Match, load_genre_index, search
from synth_workflows.glossary import Term, glossary_markdown, link_terms, load_glossary
from synth_workflows.themes import load_themes, save_theme, saved_theme, to_textual


class WorkflowsApp(App):
    TITLE = "Synth Workflows"
    CSS = """
    #nav { width: 40; border-right: solid $primary; }
    #page { padding: 0 2; }
    WorkflowsApp.-boxy #nav { border-right: heavy $primary; background: $surface; }
    WorkflowsApp.-boxy #page { border: heavy $primary; }
    WorkflowsApp.-boxy Header { background: $primary; text-style: bold; }
    """
    BINDINGS = [("g", "genres", "Genres"), ("l", "layout", "Table layout"), ("t", "next_theme", "Theme"), ("q", "quit", "Quit")]

    def __init__(self, root: Path) -> None:
        super().__init__()
        self.catalog: list[Device] = load_catalog(root)
        self.genres: list[Match] = load_genre_index(root, self.catalog)
        self.terms: list[Term] = load_glossary(root.parent / "GLOSSARY.md")
        self.glossary = Workflow("glossary", "Glossary", glossary_markdown(self.terms))
        self._themes = load_themes()
        for theme in self._themes:
            self.register_theme(to_textual(theme))
        self.theme = saved_theme()
        ours = {t.slug for t in self._themes}
        for name in [n for n in self.available_themes if n not in ours]:
            self.unregister_theme(name)  # keep the picker to our themes only

    def compose(self) -> ComposeResult:
        yield Header()
        with Horizontal():
            yield self._build_tree()
            with VerticalScroll(id="page"):
                yield Markdown(self._welcome(), id="doc", open_links=False)
        yield Footer()

    def _build_tree(self) -> Tree[Workflow | None]:
        tree: Tree[Workflow | None] = Tree("Devices", id="nav")
        tree.show_root = False
        for label, devices in group_by_kind(self.catalog):
            parent = tree.root if label is None else tree.root.add(f"[b]{label}[/]", expand=True)
            for device in devices:
                branch = parent.add(f"{device.name} [dim]{device.maker}[/]", expand=True)
                for workflow in device.workflows:
                    branch.add_leaf(workflow.title, data=workflow)
        if self.terms:
            tree.root.add_leaf("[b]Glossary[/]", data=self.glossary)
        return tree

    def _welcome(self) -> str:
        if not self.catalog:
            return "# No devices\n\nAdd a folder with an `instrument.toml` under `instruments/`."
        return "# Synth Workflows\n\nPick a workflow on the left."

    def on_mount(self) -> None:
        self.theme_changed_signal.subscribe(self, self._on_theme_changed)
        self._apply_boxy(self.theme)
        tree = self.query_one(Tree)
        tree.focus()
        first = next((n for n in _walk(tree.root) if n.data is not None), None)
        if first is not None:
            tree.move_cursor(first)

    def on_tree_node_highlighted(self, event: Tree.NodeHighlighted) -> None:
        self._show(event.node.data)

    def on_tree_node_selected(self, event: Tree.NodeSelected) -> None:
        self._show(event.node.data)

    def _show(self, workflow: Workflow | None) -> None:
        if workflow is None:
            return
        text = workflow.markdown
        if workflow is not self.glossary:
            text = link_terms(text, self.terms, lambda slug: f"term:{slug}")
        self._page(text)

    def _page(self, text: str) -> None:
        self.query_one("#doc", Markdown).update(text)
        self.query_one("#page", VerticalScroll).scroll_home(animate=False)

    def action_layout(self) -> None:
        pages = [w for d in self.catalog if d.kind == "table" for w in d.workflows]
        if pages:
            self.push_screen(TableLayout(pages))
        else:
            self.notify("There is no table.toml to draw.")

    def action_genres(self) -> None:
        self.push_screen(GenreSearch(self.genres), self._show_genre)

    def _show_genre(self, match: Match | None) -> None:
        if match is None:
            return
        self._page(match.markdown(lambda i, w: f"wf:{i}/{w}"))

    def on_markdown_link_clicked(self, event: Markdown.LinkClicked) -> None:
        """Links between pages: ``wf:<device>/<workflow>`` from genre pages,
        ``term:<slug>`` from glossary terms, ``glossary:`` back to the glossary."""
        if event.href == "glossary:":
            self._show(self.glossary)
            return
        if event.href.startswith("term:"):
            term = next((t for t in self.terms if t.slug == event.href[5:]), None)
            if term:
                self._page(term.markdown(back="glossary:"))
            return
        if not event.href.startswith("wf:"):
            return
        device_slug, _, slug = event.href[3:].partition("/")
        for item in self.catalog:
            if item.slug == device_slug:
                self._show(next((w for w in item.workflows if w.slug == slug), None))

    def action_next_theme(self) -> None:
        slugs = [t.slug for t in self._themes]
        self.theme = slugs[(slugs.index(self.theme) + 1) % len(slugs)]

    def _on_theme_changed(self, theme: TextualTheme) -> None:
        save_theme(theme.name)
        self._apply_boxy(theme.name)

    def _apply_boxy(self, slug: str) -> None:
        boxy = next((t.boxy for t in self._themes if t.slug == slug), False)
        self.set_class(boxy, "-boxy")


class TableLayout(ModalScreen[None]):
    """The table maps over the whole screen, so the device list can't squeeze them."""

    CSS = """
    TableLayout { background: $background; }
    TableLayout Markdown { padding: 0 1; }
    TableLayout MarkdownFence { margin: 0 0 1 0; }
    TableLayout MarkdownFence > Label { padding: 0; }
    """
    BINDINGS = [("p", "ports", "Map / ports"), ("escape,l", "dismiss", "Close")]

    def __init__(self, pages: list[Workflow]) -> None:
        super().__init__()
        self.pages = pages
        self.index = 0

    def compose(self) -> ComposeResult:
        with VerticalScroll():
            yield Markdown(open_links=False)
        yield Footer()

    async def on_resize(self) -> None:
        await self._draw()

    async def _draw(self) -> None:
        page = self.pages[self.index]
        # The page's padding and the scrollbar take four columns.
        text = page.fit(self.size.width - 4) if page.fit else page.markdown
        await self.query_one(Markdown).update(text)

    async def action_ports(self) -> None:
        """Switch between the plain map and the larger one with ports."""
        self.index = (self.index + 1) % len(self.pages)
        await self._draw()
        self.query_one(VerticalScroll).scroll_home(animate=False)


class GenreSearch(ModalScreen[Match | None]):
    """Type to filter genres; Enter opens the highlighted one, Esc closes."""

    CSS = """
    GenreSearch { align: center middle; }
    GenreSearch > Vertical { width: 72; height: 24; border: heavy $primary; background: $surface; }
    GenreSearch OptionList { height: 1fr; }
    """
    BINDINGS = [("escape", "dismiss(None)", "Close")]

    def __init__(self, index: list[Match]) -> None:
        super().__init__()
        self.index = index
        self.shown: list[Match] = []

    def compose(self) -> ComposeResult:
        with Vertical():
            yield Input(placeholder="Search genres, e.g. ska, 9/8, zydeco")
            yield OptionList()

    def on_mount(self) -> None:
        self._fill("")
        self.query_one(Input).focus()

    def on_input_changed(self, event: Input.Changed) -> None:
        self._fill(event.value)

    def on_input_submitted(self, event: Input.Submitted) -> None:
        options = self.query_one(OptionList)
        if self.shown:
            self.dismiss(self.shown[options.highlighted or 0])

    def on_key(self, event) -> None:
        if event.key in ("down", "up") and self.query_one(Input).has_focus:
            options = self.query_one(OptionList)
            step = 1 if event.key == "down" else -1
            options.highlighted = max(0, min(len(self.shown) - 1, (options.highlighted or 0) + step))
            event.stop()

    def on_option_list_option_selected(self, event: OptionList.OptionSelected) -> None:
        self.dismiss(self.shown[event.option_index])

    def _fill(self, query: str) -> None:
        self.shown = search(self.index, query)
        options = self.query_one(OptionList)
        options.clear_options()
        options.add_options(
            Option(f"{m.name}  [dim]{m.summary}[/]") for m in self.shown
        )
        if self.shown:
            options.highlighted = 0


def _walk(node):
    for child in node.children:
        yield child
        yield from _walk(child)
