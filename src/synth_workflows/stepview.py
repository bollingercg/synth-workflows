"""Full-screen pages for the TUI: one step at a time, a plain reader, and a link list."""

from __future__ import annotations

from collections.abc import Callable

from textual.app import ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal, Vertical, VerticalScroll
from textual.screen import ModalScreen, Screen
from textual.widgets import Footer, Markdown, OptionList, Static
from textual.widgets.option_list import Option

from synth_workflows.catalog import Workflow
from synth_workflows.steps import Card, Link, page_links, split_steps


class Reader(Screen[None]):
    """A whole page over the full screen, for the glossary and genre pages."""

    CSS = """
    Reader VerticalScroll { padding: 0 1; }
    """
    BINDINGS = [("o", "links", "Links"), ("escape,backspace", "close", "Close")]

    def __init__(self, markdown: str) -> None:
        super().__init__()
        self.markdown = markdown

    def compose(self) -> ComposeResult:
        with VerticalScroll():
            yield Markdown(self.markdown, open_links=False)
        yield Footer(show_command_palette=False)

    def action_links(self) -> None:
        self.app.push_screen(LinkPicker(page_links(self.markdown)), self.app.follow)

    def action_close(self) -> None:
        self.dismiss()

    def check_action(self, action: str, parameters: tuple[object, ...]) -> bool | None:
        return action != "links" or bool(page_links(self.markdown))


class LinkPicker(ModalScreen[str | None]):
    """The links on a page as a list, so they can be followed without a mouse."""

    CSS = """
    LinkPicker { align: center middle; }
    LinkPicker > Vertical { width: 60; max-width: 100%; height: auto; max-height: 100%;
                            border: heavy $primary; background: $surface; }
    LinkPicker OptionList { height: auto; max-height: 100%; }
    """
    BINDINGS = [("escape,o", "close", "Close")]

    def __init__(self, links: list[Link]) -> None:
        super().__init__()
        self.links = links

    def compose(self) -> ComposeResult:
        with Vertical():
            yield OptionList(*(Option(link.text) for link in self.links), markup=False)

    def on_option_list_option_selected(self, event: OptionList.OptionSelected) -> None:
        self.dismiss(self.links[event.option_index].href)

    def action_close(self) -> None:
        self.dismiss(None)


class StepView(Screen[None]):
    """One card of a workflow at a time, for reading at a distance."""

    CSS = """
    StepView #top { height: 1; padding: 0 1; }
    StepView #where { width: 1fr; color: $text-muted; text-overflow: ellipsis; text-wrap: nowrap; }
    StepView #count { width: auto; padding-left: 1; }
    StepView #section { padding: 0 1; margin-bottom: 1; text-style: bold; color: $primary; }
    StepView Markdown { padding: 0 1; }
    StepView MarkdownFence { margin: 0 0 1 0; }
    StepView MarkdownFence > Label { padding: 0; }
    StepView.-wrap MarkdownFence > Label { width: 1fr; }
    """
    BINDINGS = [
        ("space,right,pagedown", "next", "Next"),
        Binding("backspace,left,pageup", "previous", "Back", show=False),  # the footer is full at 50 columns
        ("escape", "close", "List"),
        ("o", "links", "Link"),
        ("d", "diagram('drums')", "Drums"),
        ("w", "diagram('wiring')", "Wires"),
        ("p", "diagram('table')", "Parts"),
    ]

    def __init__(self, workflow: Workflow, device: str, link: Callable[[str], str]) -> None:
        super().__init__()
        self.workflow = workflow
        self.where = f"{device}: {workflow.title}" if device else workflow.title
        self.cards = split_steps(workflow.markdown) or [Card(workflow.markdown)]
        self.link = link
        self.index = 0
        self.diagram: int | None = None  # index of the diagram shown over the current step

    @property
    def card(self) -> Card:
        return self.cards[self.index if self.diagram is None else self.diagram]

    def compose(self) -> ComposeResult:
        with Horizontal(id="top"):
            yield Static(self.where, id="where", markup=False)
            yield Static(id="count", markup=False)
        yield Static(id="section", markup=False)
        with VerticalScroll(id="card"):
            yield Markdown(open_links=False)
        yield Footer(show_command_palette=False, compact=True)

    async def on_mount(self) -> None:
        self.query_one("#card").focus()
        await self._draw()

    async def on_resize(self) -> None:
        await self._draw()

    def text(self) -> str:
        """The card as Markdown, with its wiring as a list when the drawing won't fit."""
        card = self.card
        if card.fallback and card.diagram_width > self.size.width - 4:
            return card.fallback
        return self.link(card.body)

    async def _draw(self) -> None:
        card = self.card
        self.set_class(card.kind in ("code", "step"), "-wrap")
        if card.kind == "step":
            count = f"Step {card.number} of {card.total}"
        else:
            count = {"drums": "Drums", "wiring": "Wiring", "table": "Parts"}.get(card.kind, "Note")
            if card.kind == "drums" and self.workflow.beat:
                count = "Drums (b plays)"  # the footer has no room for it at 50 columns
        self.query_one("#count", Static).update(count)
        section = self.query_one("#section", Static)
        section.update(card.section)
        section.display = bool(card.section)
        await self.query_one(Markdown).update(self.text())
        self.query_one("#card").scroll_home(animate=False)
        self.refresh_bindings()

    async def action_next(self) -> None:
        """Scroll a card that is taller than the screen, then move to the next one."""
        page = self.query_one("#card")
        if page.scroll_offset.y < page.max_scroll_y:
            page.scroll_page_down(animate=False)
        elif self.diagram is not None:
            await self.action_diagram(self.card.kind)
        elif self.index < len(self.cards) - 1:
            self.index += 1
            await self._draw()
        else:
            self.notify("That was the last step. Esc goes back to the list.")

    async def action_previous(self) -> None:
        if self.diagram is not None:
            self.diagram = None
        elif self.index:
            self.index -= 1
        else:
            return
        await self._draw()

    async def action_diagram(self, kind: str) -> None:
        """Show the nearest diagram of this kind; the same key returns to the step."""
        if self.diagram is not None and self.card.kind == kind:
            self.diagram = None
        else:
            found = [i for i, card in enumerate(self.cards) if card.kind == kind]
            self.diagram = min(found, key=lambda i: abs(i - self.index))
        await self._draw()

    def action_links(self) -> None:
        self.app.push_screen(LinkPicker(page_links(self.text())), self.app.follow)

    def action_close(self) -> None:
        self.dismiss()

    def check_action(self, action: str, parameters: tuple[object, ...]) -> bool | None:
        if action == "diagram":
            return any(card.kind == parameters[0] for card in self.cards)
        if action == "links":
            return bool(page_links(self.text()))
        return True
