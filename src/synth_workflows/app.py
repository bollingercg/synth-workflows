"""Terminal front end: instrument/workflow tree on the left, workflow on the right."""

from __future__ import annotations

from pathlib import Path

from textual.app import App, ComposeResult
from textual.containers import Horizontal, VerticalScroll
from textual.widgets import Footer, Header, Markdown, Tree

from synth_workflows.catalog import Instrument, Workflow, load_catalog


class WorkflowsApp(App):
    TITLE = "Synth Workflows"
    CSS = """
    #nav { width: 40; border-right: solid $primary; }
    #page { padding: 0 2; }
    """
    BINDINGS = [("q", "quit", "Quit")]

    def __init__(self, root: Path) -> None:
        super().__init__()
        self.catalog: list[Instrument] = load_catalog(root)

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
        for instrument in self.catalog:
            branch = tree.root.add(f"{instrument.name} [dim]{instrument.maker}[/]", expand=True)
            for workflow in instrument.workflows:
                branch.add_leaf(workflow.title, data=workflow)
        return tree

    def _welcome(self) -> str:
        if not self.catalog:
            return "# No instruments\n\nAdd a folder with an `instrument.toml` under `instruments/`."
        return "# Synth Workflows\n\nPick a workflow on the left."

    def on_mount(self) -> None:
        tree = self.query_one(Tree)
        tree.focus()
        if self.catalog and self.catalog[0].workflows:
            tree.move_cursor(tree.root.children[0].children[0])

    def on_tree_node_highlighted(self, event: Tree.NodeHighlighted) -> None:
        self._show(event.node.data)

    def on_tree_node_selected(self, event: Tree.NodeSelected) -> None:
        self._show(event.node.data)

    def _show(self, workflow: Workflow | None) -> None:
        if workflow is None:
            return
        self.query_one("#doc", Markdown).update(workflow.markdown)
        self.query_one("#page", VerticalScroll).scroll_home(animate=False)
