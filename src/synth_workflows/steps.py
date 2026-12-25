"""Split a workflow into cards, so a front end can show one step at a time.

A numbered list gives one card per item. The text around the steps, tables
and diagrams become cards of their own, in page order. A line ending in ":"
just before a list, table or diagram ("For each track:") is repeated on each
card it introduces, since it no longer sits above them on the page.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from markdown_it import MarkdownIt

from .grooves import ACCENT, HIT, REST

_parser = MarkdownIt("commonmark").enable("table")
_ARROW = "─▶"


@dataclass(frozen=True)
class Card:
    body: str
    section: str = ""
    kind: str = "note"  # "step", "note", "table", "code", "drums" or "wiring"
    number: int = 0  # place in its numbered list, for steps
    total: int = 0
    fallback: str = ""  # the same wiring as a list, for screens too narrow for the drawing

    @property
    def diagram_width(self) -> int:
        """Columns needed by the widest line inside a code block."""
        widths = [
            len(line)
            for token in _parser.parse(self.body)
            if token.type == "fence"
            for line in token.content.splitlines()
        ]
        return max(widths, default=0)


@dataclass(frozen=True)
class Link:
    text: str
    href: str


def split_steps(markdown: str) -> list[Card]:
    """The cards of a page in reading order. The title and source note are left out."""
    lines = markdown.splitlines()
    cards: list[Card] = []
    section, lead, notes = "", "", []

    def flush() -> None:
        if notes:
            cards.append(Card("\n\n".join(notes), section))
            notes.clear()

    def take_lead() -> str:
        nonlocal lead
        taken, lead = lead, ""
        return f"{taken}\n\n" if taken else ""

    tokens = _parser.parse(markdown)
    for i, token in enumerate(tokens):
        if token.level or token.map is None:
            continue
        text = "\n".join(lines[slice(*token.map)]).strip("\n")
        if token.type != "paragraph_open" and lead and token.type in ("heading_open", "hr"):
            notes.append(take_lead().strip())
        if token.type == "heading_open":
            flush()
            if token.tag != "h1":
                section = tokens[i + 1].content
        elif token.type == "hr":
            continue
        elif token.type == "ordered_list_open":
            flush()
            intro = take_lead()
            items = _items(tokens, i, lines)
            cards += [
                Card(intro + item, section, "step", n, len(items))
                for n, item in enumerate(items, 1)
            ]
        elif token.type == "table_open":
            flush()
            cards.append(Card(take_lead() + text, section, "table"))
        elif token.type in ("fence", "code_block"):
            flush()
            kind = _fence_kind(token.content)
            cards.append(Card(take_lead() + text, section, kind))
        elif token.type == "bullet_list_open" and _lists_wiring(cards, notes, text):
            last = cards.pop()
            cards.append(Card(last.body, last.section, last.kind, fallback=text))
        else:
            if text.startswith("*Source:"):
                continue
            if lead:
                notes.append(take_lead().strip())
            if token.type == "paragraph_open" and text.rstrip("*_").endswith(":"):
                lead = text
            else:
                notes.append(text)
    if lead:
        notes.append(lead)
    flush()
    return cards


def page_links(markdown: str) -> list[Link]:
    """Links to other pages of the app, in reading order, each target once."""
    links: dict[str, Link] = {}
    for block in _parser.parse(markdown):
        href, words = None, []
        for token in block.children or []:
            if token.type == "link_open":
                href, words = str(token.attrs["href"]), []
            elif token.type == "link_close" and href is not None:
                if re.match(r"(wf|term|glossary):", href):
                    links.setdefault(href, Link("".join(words), href))
                href = None
            elif href is not None:
                words.append(token.content)
    return list(links.values())


def _items(tokens, start: int, lines: list[str]) -> list[str]:
    """The items of the ordered list opening at ``start``, without their numbers."""
    items = []
    for token in tokens[start + 1 :]:
        if token.type == "ordered_list_close" and token.level == 0:
            break
        if token.type == "list_item_open" and token.level == 1:
            first, *rest = lines[slice(*token.map)]
            marker = re.match(r"\s*\d+[.)]\s*", first).end()
            rest = [line[min(marker, len(line) - len(line.lstrip())) :] for line in rest]
            items.append("\n".join([first[marker:], *rest]).strip())
    return items


def _fence_kind(content: str) -> str:
    if _ARROW in content:
        return "wiring"
    if REST in content and (HIT in content or ACCENT in content):
        return "drums"
    return "code"


def _lists_wiring(cards: list[Card], notes: list[str], text: str) -> bool:
    """Whether a bullet list repeats the wiring diagram just above it."""
    return bool(
        cards and not notes and cards[-1].kind == "wiring" and not cards[-1].fallback and "→" in text
    )
