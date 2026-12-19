"""The project glossary (GLOSSARY.md), and linking its terms from workflow pages.

Every front end links the first use of each term on a page to its definition;
each passes its own ``href(slug)`` because the TUI, site and PDF link differently.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

_TERM = re.compile(r"^\*\*(.+?)\*\*:\s*$")
# Spans a term must never be linked inside: links, [KEY] labels, inline code, HTML.
_PROTECTED = re.compile(r"\[[^\]]*\](?:\([^)]*\))?|`[^`]*`|<[^>]+>")


@dataclass(frozen=True)
class Term:
    group: str
    name: str
    definition: str
    avoid: str = ""

    @property
    def slug(self) -> str:
        return re.sub(r"[^a-z0-9]+", "-", self.name.casefold()).strip("-")

    def pattern(self) -> re.Pattern[str]:
        words = r"[\s-]+".join(re.escape(w) for w in re.split(r"[\s-]+", self.name))
        return re.compile(rf"(?<![\w-])({words}(?:e?s)?)(?![\w-])", re.IGNORECASE)

    def markdown(self, back: str | None = None) -> str:
        lines = [f"# {self.name}", "", self.definition]
        if self.avoid:
            lines += ["", f"*Avoid:* {self.avoid}"]
        lines += ["", f"*{self.group}*"]
        if back:
            lines += ["", f"[‹ Full glossary]({back})"]
        return "\n".join(lines) + "\n"


def load_glossary(path: Path) -> list[Term]:
    """Terms in file order, each tagged with its ``##`` group."""
    if not path.exists():
        return []
    terms: list[Term] = []
    group, name, body = "", None, []

    def flush() -> None:
        if name:
            definition = " ".join(line for line in body if not line.startswith("_Avoid_:"))
            avoid = next((line[8:].strip() for line in body if line.startswith("_Avoid_:")), "")
            terms.append(Term(group, name, definition.strip(), avoid))

    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if line.startswith("## "):
            flush(); name, body = None, []
            group = line[3:].strip()
        elif match := _TERM.match(line):
            flush(); body = []
            name = match.group(1)
        elif name and line:
            body.append(line)
        elif name and not line and body:
            flush(); name, body = None, []
    flush()
    return terms


def glossary_markdown(terms: list[Term], intro: str = "") -> str:
    """The whole glossary as one page, grouped, for the TUI."""
    out = ["# Glossary", ""]
    if intro:
        out += [intro, ""]
    group = None
    for term in terms:
        if term.group != group:
            group = term.group
            out += [f"## {group}", ""]
        line = f"**{term.name}**: {term.definition}"
        if term.avoid:
            line += f" *Avoid:* {term.avoid}."
        out += [line, ""]
    return "\n".join(out)


def link_terms(markdown: str, terms: list[Term], href: Callable[[str], str]) -> str:
    """Link the first use of each term, skipping headings, code and existing links."""
    lines = markdown.split("\n")
    linkable = []  # indexes of lines a term may be linked in
    fenced = False
    for i, line in enumerate(lines):
        if line.lstrip().startswith("```"):
            fenced = not fenced
        elif not fenced and not line.lstrip().startswith("#"):
            linkable.append(i)
    # Longest names first, so "Step recording" wins over "Step".
    for term in sorted(terms, key=lambda t: -len(t.name)):
        pattern = term.pattern()
        for i in linkable:
            new = _link_first(lines[i], pattern, href(term.slug))
            if new is not None:
                lines[i] = new
                break
    return "\n".join(lines)


def _link_first(line: str, pattern: re.Pattern[str], url: str) -> str | None:
    pos = 0
    for protected in [*_PROTECTED.finditer(line), None]:
        end = protected.start() if protected else len(line)
        if match := pattern.search(line, pos, end):
            return f"{line[:match.start()]}[{match.group(1)}]({url}){line[match.end():]}"
        if protected:
            pos = protected.end()
    return None


def glossary_html(terms: list[Term], id_prefix: str = "") -> str:
    """The glossary as grouped definition lists, one anchor per term."""
    from html import escape

    out, group = [], None
    for term in terms:
        if term.group != group:
            if group is not None:
                out.append("</dl>")
            group = term.group
            out.append(f"<h2>{escape(group)}</h2><dl>")
        avoid = f' <span class="avoid">Avoid: {escape(term.avoid)}</span>' if term.avoid else ""
        out.append(
            f'<dt id="{id_prefix}{term.slug}">{escape(term.name)}</dt>'
            f"<dd>{escape(term.definition)}{avoid}</dd>"
        )
    if group is not None:
        out.append("</dl>")
    return "".join(out)
