"""Terminal front end: device/workflow tree on the left, workflow on the right."""

from __future__ import annotations

from pathlib import Path

from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical, VerticalScroll
from textual.screen import ModalScreen
from textual.theme import Theme as TextualTheme
from textual.widgets import Footer, Header, Input, Markdown, OptionList, Tree
from textual.widgets.option_list import Option

from synth_workflows.beat import Beat, BeatError, Player
from synth_workflows.catalog import Device, Workflow, group_by_kind, load_catalog
from synth_workflows.genres import Match, load_genre_index, search
from synth_workflows.glossary import Term, glossary_markdown, link_terms, load_glossary
from synth_workflows.steps import page_links
from synth_workflows.stepview import LinkPicker, Reader, StepView
from synth_workflows.themes import load_themes, save_theme, saved_theme, to_textual


class WorkflowsApp(App):
    TITLE = "Synth Workflows"
    CSS = """
    #nav { width: 40; border-right: solid $primary; }
    #page { padding: 0 2; }
    WorkflowsApp.-boxy #nav { border-right: heavy $primary; background: $surface; }
    WorkflowsApp.-boxy #page { border: heavy $primary; }
    WorkflowsApp.-boxy Header { background: $primary; text-style: bold; }
    WorkflowsApp.-wall #page { display: none; }
    WorkflowsApp.-wall #nav { width: 1fr; border-right: none; }
    """
    BINDINGS = [
        ("s", "steps", "Steps"),
        ("o", "links", "Links"),
        ("backspace", "back", "Back"),
        ("b", "beat", "Beat"),
        ("g", "genres", "Genres"),
        ("l", "layout", "Table"),
        ("t", "next_theme", "Theme"),
        ("q", "quit", "Quit"),
    ]

    def __init__(self, root: Path, wall: bool = False) -> None:
        """``wall`` fills the screen with the device list, and opens every page
        full screen instead of beside it, for a small display."""
        super().__init__()
        self.wall = wall
        self.player = Player()
        self.current: Workflow | None = None  # the workflow in the page pane, if any
        self._history: list[tuple[str, Workflow | None]] = []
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
                branch = parent.add(f"{device.name} [dim]{device.maker}[/]", expand=not self.wall)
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
        self.set_class(self.wall, "-wall")
        tree = self.query_one("#nav", Tree)
        tree.focus()
        if self.wall:
            tree.guide_depth = 2
            tree.move_cursor(next((n.children[0] for n in tree.root.children if n.children), None))
            return
        first = next((n for n in _walk(tree.root) if n.data is not None), None)
        if first is not None:
            tree.move_cursor(first)

    def on_unmount(self) -> None:
        self.player.stop()

    def on_tree_node_highlighted(self, event: Tree.NodeHighlighted) -> None:
        if not self.wall:
            self._show(event.node.data)

    def on_tree_node_selected(self, event: Tree.NodeSelected) -> None:
        if event.node.data is not None:
            self.open_workflow(event.node.data)

    @property
    def full_screen(self) -> bool:
        """Whether pages open over the whole screen rather than in the page pane."""
        return self.wall or len(self.screen_stack) > 1

    def open_workflow(self, workflow: Workflow) -> None:
        if not self.full_screen:
            self._show(workflow)
        elif workflow is self.glossary:
            self.push_screen(Reader(workflow.markdown))
        else:
            self._push_steps(workflow)

    def open_link(self, href: str) -> None:
        """Follow a link between pages: ``wf:<device>/<workflow>`` from genre pages,
        ``term:<slug>`` from glossary terms, ``glossary:`` back to the glossary."""
        if href == "glossary:":
            self.open_workflow(self.glossary)
        elif href.startswith("term:"):
            term = next((t for t in self.terms if t.slug == href[5:]), None)
            if term:
                self._open_page(term.markdown(back="glossary:"))
        elif href.startswith("wf:"):
            device_slug, _, slug = href[3:].partition("/")
            for item in self.catalog:
                if item.slug == device_slug:
                    workflow = next((w for w in item.workflows if w.slug == slug), None)
                    if workflow:
                        self.open_workflow(workflow)

    def link_terms(self, markdown: str) -> str:
        return link_terms(markdown, self.terms, lambda slug: f"term:{slug}")

    @property
    def _table_pages(self) -> list[Workflow]:
        return [w for d in self.catalog if d.kind == "table" for w in d.workflows]

    def _push_steps(self, workflow: Workflow) -> None:
        if workflow in self._table_pages:  # maps, with no steps to split
            self.push_screen(TableLayout(self._table_pages, self._table_pages.index(workflow)))
            return
        device = next((d.name for d in self.catalog if workflow in d.workflows), "")
        self.push_screen(StepView(workflow, device, self.link_terms))

    def _open_page(self, text: str) -> None:
        if self.full_screen:
            self.push_screen(Reader(text))
        else:
            self._page(text)

    def _show(self, workflow: Workflow | None) -> None:
        if workflow is None or workflow is self.current:
            return
        text = workflow.markdown
        if workflow is not self.glossary:
            text = self.link_terms(text)
        self._page(text, workflow)

    def _page(self, text: str, workflow: Workflow | None = None, remember: bool = True) -> None:
        doc = self.query_one("#doc", Markdown)
        if remember:
            self._history.append((doc.source, self.current))
        self.current = workflow
        doc.update(text)
        self.refresh_bindings()
        self.query_one("#page", VerticalScroll).scroll_home(animate=False)

    def action_layout(self) -> None:
        if self._table_pages:
            self.push_screen(TableLayout(self._table_pages))
        else:
            self.notify("There is no table.toml to draw.")

    def action_steps(self) -> None:
        if self.current is None or self.current is self.glossary:
            self.notify("Pick a workflow first.")
        else:
            self._push_steps(self.current)

    def action_links(self) -> None:
        links = page_links(self.query_one("#doc", Markdown).source)
        if links:
            self.push_screen(LinkPicker(links), self.follow)
        else:
            self.notify("No links on this page.")

    def follow(self, href: str | None) -> None:
        if href:
            self.open_link(href)

    def action_back(self) -> None:
        """Return to the page shown before this one."""
        if self._history:
            text, workflow = self._history.pop()
            self._page(text, workflow, remember=False)

    @property
    def beat(self) -> Beat | None:
        """The beat of the page on screen, if a device can play it."""
        if isinstance(self.screen, StepView):
            return self.screen.workflow.beat
        if self.full_screen or self.current is None:
            return None
        return self.current.beat

    def action_beat(self) -> None:
        """Play this page's beat on the device, or stop the one playing."""
        if self.player.playing:
            self.player.stop()
            self.notify("Stopped.")
            return
        beat = self.beat
        try:
            self.player.play(beat)
        except BeatError as error:
            self.notify(str(error), severity="error")
            return
        self.notify(f"Playing {beat.name} on the {beat.device} at {beat.bpm} BPM. b stops it.")

    def check_action(self, action: str, parameters: tuple[object, ...]) -> bool | None:
        """The page pane's own keys mean nothing while pages open full screen."""
        if action in ("steps", "links", "back") and self.full_screen:
            return False
        if action == "beat":
            return self.player.playing or self.beat is not None
        return True

    def action_genres(self) -> None:
        self.push_screen(GenreSearch(self.genres), self._show_genre)

    def _show_genre(self, match: Match | None) -> None:
        if match is None:
            return
        self._open_page(match.markdown(lambda i, w: f"wf:{i}/{w}"))

    def on_markdown_link_clicked(self, event: Markdown.LinkClicked) -> None:
        self.open_link(event.href)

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
    BINDINGS = [
        ("space", "page_down", "Scroll"),
        ("p", "ports", "Map / ports"),
        ("escape,l,backspace", "dismiss", "Close"),
    ]

    def __init__(self, pages: list[Workflow], index: int = 0) -> None:
        super().__init__()
        self.pages = pages
        self.index = index

    def compose(self) -> ComposeResult:
        with VerticalScroll():
            yield Markdown(open_links=False)
        yield Footer(show_command_palette=False)

    async def on_resize(self) -> None:
        await self._draw()

    async def _draw(self) -> None:
        page = self.pages[self.index]
        # The page's padding and the scrollbar take four columns.
        text = page.fit(self.size.width - 4) if page.fit else page.markdown
        await self.query_one(Markdown).update(text)

    def action_page_down(self) -> None:
        self.query_one(VerticalScroll).scroll_page_down(animate=False)

    async def action_ports(self) -> None:
        """Switch between the plain map and the larger one with ports."""
        self.index = (self.index + 1) % len(self.pages)
        await self._draw()
        self.query_one(VerticalScroll).scroll_home(animate=False)


class GenreSearch(ModalScreen[Match | None]):
    """Type to filter genres; Enter opens the highlighted one, Esc closes."""

    CSS = """
    GenreSearch { align: center middle; }
    GenreSearch > Vertical { width: 72; height: 24; max-width: 100%; max-height: 100%; border: heavy $primary; background: $surface; }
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
