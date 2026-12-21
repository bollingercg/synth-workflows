"""MIDI and audio routings stored once and drawn wherever a workflow asks.

Each routing is ``routings/<slug>.toml``: a ``name`` and a list of
``[[connection]]`` tables, each one cable or link from one device's port to
another's. ``from`` and ``to`` name a device by its folder slug, or give free
text such as "Computer" for anything without workflows.
"""

from __future__ import annotations

import re
import tomllib
from dataclasses import dataclass
from pathlib import Path

_BLOCK = re.compile(r"^```routing\n(.+?)\n```$", re.MULTILINE)
_SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
_DEFAULT_PORTS = {
    "usb": ("USB", "USB"),
    "din": ("MIDI Out", "MIDI In"),
    "trs": ("MIDI Out", "MIDI In"),
    "cv": ("CV Out", "CV In"),
    "audio": ("Out", "In"),
    "virtual": ("", ""),
}
_CABLE_NAMES = {"usb": "USB", "din": "DIN", "trs": "TRS", "cv": "CV"}
FLOWS = ("notes", "clock", "transport", "cc", "audio")


class RoutingError(ValueError):
    """A routing file or a routing block that can't be used."""


@dataclass(frozen=True)
class Connection:
    source: str
    source_port: str
    target: str
    target_port: str
    cable: str
    flows: tuple[str, ...]
    channel: int | None = None

    def label(self) -> str:
        """Ports, cable, channel and flows, e.g. ``MIDI Out → MIDI In · DIN · ch 1 · notes``."""
        ports = (
            self.source_port
            if self.source_port == self.target_port
            else " → ".join(p for p in (self.source_port, self.target_port) if p)
        )
        cable = _CABLE_NAMES.get(self.cable, self.cable)
        parts = [ports, "" if cable == ports else cable]
        if self.channel is not None:
            parts.append(f"ch {self.channel}")
        parts.append(", ".join(self.flows))
        return " · ".join(p for p in parts if p)


@dataclass(frozen=True)
class Routing:
    slug: str
    name: str
    connections: tuple[Connection, ...]

    def diagram(self) -> str:
        """The connections as a text tree, then the same connections as a list.

        Each tree starts at a device that only sends (or the first
        connection's source when every device also receives). A device met a
        second time is marked "(see above)" instead of drawn again, so the
        tree never needs crossing lines; the list underneath always shows
        every connection, whatever the shape.
        """
        targets = {c.target for c in self.connections}
        roots = list(dict.fromkeys(c.source for c in self.connections if c.source not in targets))
        left = list(self.connections)
        drawn: set[str] = set()
        lines: list[str] = []

        def walk(device: str, prefix: str) -> None:
            children = [c for c in left if c.source == device]
            for c in children:
                left.remove(c)
            for i, c in enumerate(children):
                last = i == len(children) - 1
                seen = c.target in drawn
                lines.append(
                    f"{prefix}{'└─' if last else '├─'} {c.label()} ─▶ {c.target}"
                    + (" (see above)" if seen else "")
                )
                if not seen:
                    drawn.add(c.target)
                    walk(c.target, prefix + ("   " if last else "│  "))

        while left:
            root = roots.pop(0) if roots else left[0].source
            if not any(c.source == root for c in left):
                continue
            lines.append(root + (" (see above)" if root in drawn else ""))
            drawn.add(root)
            walk(root, "")
        listing = "\n".join(f"- {c.source} → {c.target}: {c.label()}" for c in self.connections)
        return "```\n" + "\n".join(lines) + "\n```\n\n" + listing

    def page(self) -> str:
        """A full page for the Routings section."""
        return f"# {self.name}\n\n{self.diagram()}\n"


def load_routings(folder: Path, names: dict[str, str]) -> dict[str, Routing]:
    """Every routing in ``folder``, by slug. ``names`` maps device slugs to names."""
    if not folder.is_dir():
        return {}
    routings = {}
    for path in sorted(folder.glob("*.toml")):
        meta = tomllib.loads(path.read_text(encoding="utf-8"))
        connections = tuple(_connection(path.stem, c, names) for c in meta.get("connection", []))
        routings[path.stem] = Routing(slug=path.stem, name=meta["name"], connections=connections)
    return routings


def expand(markdown: str, routings: dict[str, Routing]) -> str:
    """Replace every routing block with that routing's diagram."""

    def diagram(match: re.Match) -> str:
        slug = match.group(1).strip()
        if slug not in routings:
            raise RoutingError(f"unknown routing {slug!r}")
        return routings[slug].diagram()

    return _BLOCK.sub(diagram, markdown)


def _connection(slug: str, raw: dict, names: dict[str, str]) -> Connection:
    for key in ("from", "to", "cable", "flows"):
        if key not in raw:
            raise RoutingError(f"{slug}: a connection has no {key!r}")
    cable = raw["cable"]
    if cable not in _DEFAULT_PORTS:
        raise RoutingError(f"{slug}: cable {cable!r} must be one of {', '.join(_DEFAULT_PORTS)}")
    flows = tuple(raw["flows"])
    if not flows or set(flows) - set(FLOWS):
        raise RoutingError(f"{slug}: flows {list(flows)} must be some of {', '.join(FLOWS)}")
    channel = raw.get("channel")
    if channel is not None and (type(channel) is not int or not 1 <= channel <= 16):
        raise RoutingError(f"{slug}: channel {channel!r} must be 1 to 16")
    out_port, in_port = _DEFAULT_PORTS[cable]
    return Connection(
        source=_device(slug, raw["from"], names),
        source_port=raw.get("from_port", out_port),
        target=_device(slug, raw["to"], names),
        target_port=raw.get("to_port", in_port),
        cable=cable,
        flows=flows,
        channel=channel,
    )


def _device(slug: str, value: str, names: dict[str, str]) -> str:
    """A device's name for a slug; free text (capitals or spaces) as written."""
    if not _SLUG.match(value):
        return value
    if value not in names:
        raise RoutingError(f"{slug}: unknown device {value!r}; free text needs a capital letter or a space")
    return names[value]
