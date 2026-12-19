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

from .grooves import expand, load_grooves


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
    kind: str = "instrument"


KINDS = {
    "instrument": "Instruments",
    "controller": "MIDI controllers",
    "software": "Software",
    "groove": "Grooves",
}


def load_catalog(root: Path) -> list[Instrument]:
    """Return the enabled instruments under ``root``, sorted by order then name.

    Groove blocks in workflows are expanded from the ``grooves/`` folder next
    to ``root``, and the grooves themselves come last as one extra entry of
    kind "groove", so every front end lists them with no code of its own.
    """
    grooves = load_grooves(root.parent / "grooves")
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
                kind=meta.get("kind", "instrument"),
                workflows=[_load_workflow(f, grooves) for f in sorted(folder.glob("*.md"))],
            )
        )
    instruments.sort(key=lambda i: (i.order, i.name))
    if grooves:
        pages = [Workflow(slug=g.slug, title=g.name, markdown=g.page()) for g in grooves.values()]
        instruments.append(
            Instrument(slug="grooves", name="Drum grooves", maker="", order=10_000,
                       workflows=sorted(pages, key=lambda w: w.title), kind="groove")
        )
    return instruments


def group_by_kind(catalog: list[Instrument]) -> list[tuple[str | None, list[Instrument]]]:
    """Group instruments under headings, in KINDS order.

    With only one kind present the heading is None, so front ends can skip a
    pointless extra level.
    """
    groups = [
        (label, [i for i in catalog if i.kind == kind])
        for kind, label in KINDS.items()
    ]
    groups = [(label, items) for label, items in groups if items]
    unknown = [i for i in catalog if i.kind not in KINDS]
    if unknown:
        groups.append(("Other", unknown))
    if len(groups) <= 1:
        return [(None, catalog)]
    return groups


def default_root() -> Path:
    """The instruments/ folder in the current directory, else the one in the repo."""
    here = Path.cwd() / "instruments"
    if here.is_dir():
        return here
    return Path(__file__).resolve().parents[2] / "instruments"


def _load_workflow(path: Path, grooves) -> Workflow:
    markdown = expand(path.read_text(encoding="utf-8"), grooves)
    heading = re.search(r"^# (.+)$", markdown, re.MULTILINE)
    if heading:
        title = heading.group(1).strip()
    else:
        words = re.sub(r"^\d+-", "", path.stem).replace("-", " ")
        title = words.capitalize()
    return Workflow(slug=path.stem, title=title, markdown=markdown)
