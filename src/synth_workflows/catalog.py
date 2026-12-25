"""Load devices and their workflows from the instruments/ folder.

Each device is a folder holding an ``instrument.toml`` and one Markdown
file per workflow. Set ``enabled = false`` in the toml to hide a device
from every front end without deleting it.
"""

from __future__ import annotations

import re
import tomllib
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

from . import routings as _routings
from .beat import Beat
from .grooves import Groove, expand, load_grooves, used
from .table import PORTS_TITLE, TITLE as TABLE_TITLE, load_table, ports_page, table_page


@dataclass(frozen=True)
class Workflow:
    slug: str
    title: str
    markdown: str
    beat: Beat | None = None  # the page's groove, when a device can play it over MIDI
    # The page redrawn for a number of columns, for diagrams that can adapt.
    fit: Callable[[int], str] | None = field(default=None, compare=False)


@dataclass(frozen=True)
class Device:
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
    "routing": "Routings",
    "table": "Table",
}


def load_catalog(root: Path) -> list[Device]:
    """Return the enabled devices under ``root``, sorted by order then name.

    Groove blocks in workflows are expanded from the ``grooves/`` folder next
    to ``root``, and the grooves themselves come last as one extra entry of
    kind "groove", so every front end lists them with no code of its own.
    Routing blocks and the ``routings/`` folder work the same way, after the
    grooves; routings may name disabled devices too. The map of the gear table,
    ``table.toml``, comes last.
    """
    grooves = load_grooves(root.parent / "grooves")
    metas = {}
    for folder in sorted(p for p in root.iterdir() if p.is_dir()):
        meta_file = folder / "instrument.toml"
        if meta_file.exists():
            metas[folder] = tomllib.loads(meta_file.read_text(encoding="utf-8"))
    names = {f.name: m["name"] for f, m in metas.items()}
    routings = _routings.load_routings(root.parent / "routings", names)
    table = load_table(root.parent / "table.toml", names, routings)
    beats = {
        g.slug: _beat(g, meta)
        for g in grooves.values()
        for folder, meta in metas.items()
        if folder.name == g.play.get("device") and "midi" in meta and meta.get("enabled", True)
    }
    devices = []
    for folder, meta in metas.items():
        if not meta.get("enabled", True):
            continue
        devices.append(
            Device(
                slug=folder.name,
                name=meta["name"],
                maker=meta.get("maker", ""),
                order=meta.get("order", 100),
                kind=meta.get("kind", "instrument"),
                workflows=[_load_workflow(f, grooves, routings, beats) for f in sorted(folder.glob("*.md"))],
            )
        )
    devices.sort(key=lambda i: (i.order, i.name))
    hardware = [d.name for d in devices if d.kind != "software"]
    if grooves:
        pages = [
            Workflow(slug=g.slug, title=g.name, markdown=g.page(), beat=beats.get(g.slug))
            for g in grooves.values()
        ]
        devices.append(
            Device(slug="grooves", name="Drum grooves", maker="", order=10_000,
                       workflows=sorted(pages, key=lambda w: w.title), kind="groove")
        )
    if routings:
        pages = [Workflow(slug=r.slug, title=r.name, markdown=r.page()) for r in routings.values()]
        devices.append(
            Device(slug="routings", name="MIDI and audio routings", maker="", order=10_001,
                   workflows=sorted(pages, key=lambda w: w.title), kind="routing")
        )
    if table:
        ports = {m["name"]: m.get("ports", []) for m in metas.values()}
        pages = [
            Workflow(slug="layout", title=TABLE_TITLE, markdown=table_page(table, hardware)),
            Workflow(slug="ports", title=PORTS_TITLE, markdown=ports_page(table, ports),
                     fit=lambda width: ports_page(table, ports, width)),
        ]
        devices.append(
            Device(slug="table", name="Gear table", maker="", order=10_002,
                   workflows=pages, kind="table")
        )
    return devices


def group_by_kind(catalog: list[Device]) -> list[tuple[str | None, list[Device]]]:
    """Group devices under headings, in KINDS order.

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


def _beat(groove: Groove, meta: dict) -> Beat:
    return Beat(
        name=groove.name,
        device=meta["name"],
        port=meta["midi"]["port"],
        channel=meta["midi"]["channel"],
        bpm=groove.play["bpm"],
        step=groove.step,
        lanes=tuple((track, groove.lanes[lane]) for lane, track in groove.play["tracks"].items()),
    )


def _load_workflow(path: Path, grooves, routings, beats: dict[str, Beat]) -> Workflow:
    source = path.read_text(encoding="utf-8")
    beat = next((beats[slug] for slug in used(source) if slug in beats), None)
    markdown = expand(source, grooves)
    markdown = _routings.expand(markdown, routings)
    heading = re.search(r"^# (.+)$", markdown, re.MULTILINE)
    if heading:
        title = heading.group(1).strip()
    else:
        words = re.sub(r"^\d+-", "", path.stem).replace("-", " ")
        title = words.capitalize()
    return Workflow(slug=path.stem, title=title, markdown=markdown, beat=beat)
