"""Load instruments and their workflows from the instruments/ folder.

Each instrument is a folder holding an ``instrument.toml`` and one Markdown
file per workflow. Set ``enabled = false`` in the toml to hide an instrument
from every front end without deleting it.
"""

from __future__ import annotations

import re
import tomllib
from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class Workflow:
    slug: str
    title: str
    markdown: str


@dataclass(frozen=True)
class Instrument:
    slug: str
    name: str
    maker: str
    order: int
    workflows: list[Workflow] = field(default_factory=list)


def load_catalog(root: Path) -> list[Instrument]:
    """Return the enabled instruments under ``root``, sorted by order then name."""
    instruments = []
    for folder in sorted(p for p in root.iterdir() if p.is_dir()):
        meta_file = folder / "instrument.toml"
        if not meta_file.exists():
            continue
        meta = tomllib.loads(meta_file.read_text(encoding="utf-8"))
        if not meta.get("enabled", True):
            continue
        instruments.append(
            Instrument(
                slug=folder.name,
                name=meta["name"],
                maker=meta.get("maker", ""),
                order=meta.get("order", 100),
                workflows=[_load_workflow(f) for f in sorted(folder.glob("*.md"))],
            )
        )
    return sorted(instruments, key=lambda i: (i.order, i.name))


def default_root() -> Path:
    """The instruments/ folder in the current directory, else the one in the repo."""
    here = Path.cwd() / "instruments"
    if here.is_dir():
        return here
    return Path(__file__).resolve().parents[2] / "instruments"


def _load_workflow(path: Path) -> Workflow:
    markdown = path.read_text(encoding="utf-8")
    heading = re.search(r"^# (.+)$", markdown, re.MULTILINE)
    if heading:
        title = heading.group(1).strip()
    else:
        words = re.sub(r"^\d+-", "", path.stem).replace("-", " ")
        title = words.capitalize()
    return Workflow(slug=path.stem, title=title, markdown=markdown)
