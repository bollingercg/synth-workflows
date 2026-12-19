"""Genre lookup: which styles this app covers, and where they are in the book.

``genres.toml`` (public) lists the genres the app has content for, with
search aliases, their grooves, and a workflow key matched against workflow
file names (``"ska"`` matches ``02-ska-4-bar.md`` on every device).

The full style index of *The Drummer's Bible* is copyrighted, so it is never
stored in the repo: ``book_index`` reads it from the owner's git-ignored copy
of the PDF, when there is one, and the lookup adds those page numbers and the
styles the app doesn't cover yet.
"""

from __future__ import annotations

import re
import shutil
import subprocess
import tomllib
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

from .catalog import Instrument

BOOK = "The Drummer's Bible"
_ENTRY = re.compile(r"([A-Z][^.\n]*?[A-Za-z)])\s*(?:\.\s*){3,}(\d+)")


@dataclass(frozen=True)
class Genre:
    name: str
    aliases: tuple[str, ...] = ()
    grooves: tuple[str, ...] = ()
    workflows: str = ""
    book: tuple[str, ...] = ()


@dataclass(frozen=True)
class WorkflowLink:
    instrument_slug: str
    instrument: str
    slug: str
    title: str


@dataclass
class Match:
    name: str
    page: int | None = None
    aliases: tuple[str, ...] = ()
    grooves: list[tuple[str, str]] = field(default_factory=list)
    workflows: list[WorkflowLink] = field(default_factory=list)

    @property
    def slug(self) -> str:
        return re.sub(r"[^a-z0-9]+", "-", self.name.casefold()).strip("-")

    @property
    def has_content(self) -> bool:
        return bool(self.grooves or self.workflows)

    @property
    def summary(self) -> str:
        """One line for a search result."""
        parts = []
        if self.grooves:
            parts.append("groove" if len(self.grooves) == 1 else f"{len(self.grooves)} grooves")
        if self.workflows:
            parts.append(f"{len(self.workflows)} workflows")
        if not parts:
            parts.append("not in the app yet")
        if self.page:
            parts.append(f"book p. {self.page}")
        return " · ".join(parts)

    def markdown(self, link: Callable[[str, str], str]) -> str:
        """A page for this genre; ``link(instrument_slug, workflow_slug)`` makes each href."""
        lines = [f"# {self.name}", ""]
        if self.aliases:
            lines += [f"Also known as: {', '.join(self.aliases)}.", ""]
        if self.page:
            lines += [f"*{BOOK}*, p. {self.page}.", ""]
        if self.grooves:
            lines += ["## Grooves", ""]
            lines += [f"- [{title}]({link('grooves', slug)})" for slug, title in self.grooves]
            lines.append("")
        if self.workflows:
            lines += ["## Workflows", ""]
            lines += [
                f"- {w.instrument}: [{w.title}]({link(w.instrument_slug, w.slug)})"
                for w in self.workflows
            ]
            lines.append("")
        if not self.has_content:
            lines += ["Not in the app yet.", ""]
        return "\n".join(lines)


def load_genres(path: Path) -> list[Genre]:
    """The public genre list. A missing file means no genres."""
    if not path.is_file():
        return []
    data = tomllib.loads(path.read_text(encoding="utf-8"))
    return [
        Genre(
            name=g["name"],
            aliases=tuple(g.get("aliases", ())),
            grooves=tuple(g.get("grooves", ())),
            workflows=g.get("workflows", ""),
            book=tuple(g.get("book", ())),
        )
        for g in data.get("genre", [])
    ]


def parse_book_index(text: str) -> dict[str, int]:
    """Style → page from the text of the book's two-column Quick Reference."""
    return {name.strip(): int(page) for name, page in _ENTRY.findall(text)}


def book_index(pdf: Path) -> dict[str, int]:
    """The Quick Reference (pages 5–6 of the excerpt) from the owner's own PDF.

    Empty when the PDF or ``pdftotext`` (poppler) is missing.
    """
    if not pdf.is_file() or not shutil.which("pdftotext"):
        return {}
    result = subprocess.run(
        ["pdftotext", "-layout", "-f", "5", "-l", "6", str(pdf), "-"],
        capture_output=True,
        text=True,
        check=False,
    )
    return parse_book_index(result.stdout) if result.returncode == 0 else {}


def build_index(
    genres: list[Genre], catalog: list[Instrument], book: dict[str, int]
) -> list[Match]:
    """Covered genres first, in file order; then book styles the app lacks, A–Z."""
    groove_titles = {
        w.slug: w.title for i in catalog if i.kind == "groove" for w in i.workflows
    }
    claimed: set[str] = set()
    matches = []
    for genre in genres:
        pages = [book[name] for name in genre.book if name in book]
        claimed.update(genre.book)
        matches.append(
            Match(
                name=genre.name,
                page=pages[0] if pages else None,
                aliases=genre.aliases,
                grooves=[(s, groove_titles[s]) for s in genre.grooves if s in groove_titles],
                workflows=_workflows(catalog, genre.workflows),
            )
        )
    matches += [
        Match(name=name, page=page)
        for name, page in sorted(book.items())
        if name not in claimed
    ]
    return matches


def search(index: list[Match], query: str) -> list[Match]:
    """Matches whose name or an alias has a word starting with ``query``, ignoring case."""
    q = query.strip()
    if not q:
        return list(index)
    word = re.compile(r"(?:^|(?<=[\s(/-]))" + re.escape(q), re.IGNORECASE)
    return [m for m in index if any(word.search(n) for n in (m.name, *m.aliases))]


def _workflows(catalog: list[Instrument], key: str) -> list[WorkflowLink]:
    if not key:
        return []
    return [
        WorkflowLink(i.slug, i.name, w.slug, w.title)
        for i in catalog
        if i.kind != "groove"
        for w in i.workflows
        if key in w.slug.split("-")
    ]


def load_genre_index(
    instruments_root: Path, catalog: list[Instrument], with_book: bool = True
) -> list[Match]:
    """The lookup for an instruments folder: ``genres.toml`` next to it, plus
    the book's index from ``manuals/`` when ``with_book`` and the PDF exists.
    Public builds (site, PDF) pass ``with_book=False``."""
    base = instruments_root.parent
    book = book_index(base / "manuals" / "drummers-bible-excerpt.pdf") if with_book else {}
    return build_index(load_genres(base / "genres.toml"), catalog, book)
