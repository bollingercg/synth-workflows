"""Terminal front end: instrument/workflow tree on the left, workflow on the right."""

from __future__ import annotations

from pathlib import Path

from textual.app import App, ComposeResult
from textual.containers import Horizontal, VerticalScroll
from textual.theme import Theme as TextualTheme
from textual.widgets import Footer, Header, Markdown, Tree

from synth_workflows.catalog import Instrument, Workflow, group_by_kind, load_catalog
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
    BINDINGS = [("t", "next_theme", "Theme"), ("q", "quit", "Quit")]

    def __init__(self, root: Path) -> None:
        super().__init__()
        self.catalog: list[Instrument] = load_catalog(root)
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
                yield Markdown(self._welcome(), id="doc")
        yield Footer()

    def _build_tree(self) -> Tree[Workflow | None]:
        tree: Tree[Workflow | None] = Tree("Instruments", id="nav")
        tree.show_root = False
        for label, instruments in group_by_kind(self.catalog):
            parent = tree.root if label is None else tree.root.add(f"[b]{label}[/]", expand=True)
            for instrument in instruments:
                branch = parent.add(f"{instrument.name} [dim]{instrument.maker}[/]", expand=True)
                for workflow in instrument.workflows:
                    branch.add_leaf(workflow.title, data=workflow)
        return tree

    def _welcome(self) -> str:
        if not self.catalog:
            return "# No instruments\n\nAdd a folder with an `instrument.toml` under `instruments/`."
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
        self.query_one("#doc", Markdown).update(workflow.markdown)
        self.query_one("#page", VerticalScroll).scroll_home(animate=False)

    def action_next_theme(self) -> None:
        slugs = [t.slug for t in self._themes]
        self.theme = slugs[(slugs.index(self.theme) + 1) % len(slugs)]

    def _on_theme_changed(self, theme: TextualTheme) -> None:
        save_theme(theme.name)
        self._apply_boxy(theme.name)

    def _apply_boxy(self, slug: str) -> None:
        boxy = next((t.boxy for t in self._themes if t.slug == slug), False)
        self.set_class(boxy, "-boxy")


def _walk(node):
    for child in node.children:
        yield child
        yield from _walk(child)
