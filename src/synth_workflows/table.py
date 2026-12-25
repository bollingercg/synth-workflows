"""The gear table as ASCII maps, drawn from ``table.toml``.

The file holds one ``[[layout]]`` per map, such as the current table and a
planned one. ``rows`` lists the devices left to right, one list per row, back of the table
first. Each row is spread evenly over the same width, so a lone device sits in
the centre. Devices listed under ``arms`` are drawn hanging from a mount at the
back of the table. The map is not to scale.
"""

from __future__ import annotations

import textwrap
import tomllib
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from .routings import Connection, Routing

TITLE = "Table layout"
PORTS_TITLE = "Table ports and connections"
_MIN_WIDTH = 41
_NAME_WIDTH = 9  # longer names wrap onto more lines
_FAR_WIDTH = 10  # the same, for the device at the other end of a port


class TableError(ValueError):
    """A table file that can't be drawn."""


@dataclass(frozen=True)
class Layout:
    rows: tuple[tuple[str, ...], ...]  # device names, "" for a gap
    arms: frozenset[str] = frozenset()  # names of the devices on arms
    name: str = ""
    note: str = ""
    connections: tuple[Connection, ...] = ()


@dataclass(frozen=True)
class Table:
    layouts: tuple[Layout, ...]
    off_table: tuple[str, ...] = ()  # names of devices deliberately in no layout


def load_table(
    path: Path, names: dict[str, str], routings: dict[str, Routing] | None = None
) -> Table | None:
    """The table in ``path``, or None without a file. ``names`` maps slugs to names."""
    if not path.is_file():
        return None
    raw = tomllib.loads(path.read_text(encoding="utf-8"))
    layouts = tuple(_layout(path.name, item, names, routings or {}) for item in raw.get("layout", []))
    if not layouts:
        raise TableError(f"{path.name}: needs at least one [[layout]]")
    off_table = tuple(_name(path.name, value, names) for value in raw.get("off_table", []))
    for name in off_table:
        if any(name in row for layout in layouts for row in layout.rows):
            raise TableError(f"{path.name}: {name} is in a layout and under off_table")
    return Table(layouts, off_table)


def _layout(file: str, raw: dict, names: dict[str, str], routings: dict[str, Routing]) -> Layout:
    if not raw.get("name"):
        raise TableError(f"{file}: a layout has no 'name'")
    where = f"{file}: {raw['name']}"
    rows = raw.get("rows")
    if (
        not isinstance(rows, list)
        or not all(isinstance(r, list) and all(isinstance(c, str) for c in r) for r in rows)
        or not any(c for r in rows for c in r)
    ):
        raise TableError(f"{where}: 'rows' must be lists of device names, with at least one device")
    placed = [_name(where, cell, names) for row in rows for cell in row if cell]
    for name in placed:
        if placed.count(name) > 1:
            raise TableError(f"{where}: {name} is on the table twice")
    arms = frozenset(_name(where, value, names) for value in raw.get("arms", []))
    if arms - set(placed):
        raise TableError(f"{where}: on an arm but not in rows: {', '.join(sorted(arms - set(placed)))}")
    wired = raw.get("routings", [])
    for slug in wired:
        if slug not in routings:
            raise TableError(f"{where}: unknown routing {slug!r}")
    return Layout(
        rows=tuple(tuple(_name(where, c, names) if c else "" for c in row) for row in rows),
        arms=arms,
        name=raw["name"],
        note=raw.get("note", ""),
        connections=tuple(dict.fromkeys(c for slug in wired for c in routings[slug].connections)),
    )


def table_page(table: Table, devices: list[str]) -> str:
    """Every layout's map, then whichever of ``devices`` have no place yet."""
    parts = [f"# {TITLE}", "Seen from where you stand. Not to scale."]
    if any(layout.arms for layout in table.layouts):
        parts.append("`(o)` and `||` mark an adjustable arm attached near the back of the table.")
    for layout in table.layouts:
        parts += [f"## {layout.name}", f"```\n{draw(layout)}\n```"]
        if layout.note:
            parts.append(layout.note)
    known = {name for layout in table.layouts for row in layout.rows for name in row}
    missing = [name for name in devices if name not in known.union(table.off_table)]
    if missing:
        parts += ["## Not placed yet", "\n".join(f"- {name}" for name in missing)]
    return "\n\n".join(parts) + "\n"


def ports_page(table: Table, ports: dict[str, list[str]], width: int | None = None) -> str:
    """Every layout's map with each device's ports and what they connect to.

    ``ports`` lists each device's ports by name. A map wider than ``width``
    columns becomes the same boxes without the table around them, as many side
    by side as fit.
    """
    parts = [
        f"# {PORTS_TITLE}",
        "`>` sends to, `<` receives from, `-` has no connection recorded.",
    ]
    for layout in table.layouts:
        parts.append(f"## {layout.name}")
        on_table = [name for row in layout.rows for name in row if name]
        ends = [end for c in layout.connections for end in (c.source, c.target)]
        others = [name for name in dict.fromkeys(ends) if name not in on_table]

        def box(name: str) -> list[str]:
            return _port_box(name, ports.get(name, []), layout.connections) if name else []

        text = draw(layout, box)
        columns = text.index("\n")
        if width is not None and columns > width:
            text, columns = _flow([box(name) for name in on_table], width), width
        parts.append(f"```\n{text}\n```")
        if others:
            parts += ["Not on the map, but connected:", f"```\n{_flow([box(n) for n in others], columns)}\n```"]
    return "\n\n".join(parts) + "\n"


def _port_box(name: str, ports: list[str], connections: tuple[Connection, ...]) -> list[str]:
    """A box titled with the device's name, holding a line per port and device it connects to."""
    links: dict[str, list[str]] = {port: [] for port in ports}
    for c in connections:
        if c.source == name:
            links.setdefault(c.source_port, []).append(f"> {c.target}")
        if c.target == name:
            links.setdefault(c.target_port, []).append(f"< {c.source}")
    label = max(map(len, links), default=0)
    lines = []
    for port, far_ends in links.items():
        for i, far in enumerate(far_ends or ["-"]):
            wrapped = textwrap.wrap(far[2:], _FAR_WIDTH) or [""]
            lines.append(f"{port if i == 0 else '':{label}} {far[0]} {wrapped[0]}")
            lines += [f"{'':{label}}   {more}" for more in wrapped[1:]]
    inner = max(map(len, [f"{name} --", *lines]))
    return [
        f"+{f' {name} '.ljust(inner + 2, '-')}+",
        *(f"| {line.ljust(inner)} |" for line in lines),
        f"+{'-' * (inner + 2)}+",
    ]


def _flow(boxes: list[list[str]], width: int) -> str:
    """Boxes side by side, starting a new line of them whenever ``width`` is full."""
    shelves: list[list[list[str]]] = []
    for box in boxes:
        used = sum(len(b[0]) + 1 for b in shelves[-1]) if shelves else 0
        if not shelves or used + len(box[0]) > width:
            shelves.append([])
        shelves[-1].append(box)
    lines = []
    for shelf in shelves:
        for i in range(max(map(len, shelf))):
            lines.append(" ".join(b[i] if i < len(b) else " " * len(b[0]) for b in shelf).rstrip())
    return "\n".join(lines)


def draw(layout: Layout, box_for: Callable[[str], list[str]] | None = None) -> str:
    """The table's outline with a box for each device, in plain ASCII.

    ``box_for`` draws a device's box from its name; by default it holds just the name.
    """
    drawn = [[(name, (box_for or _box)(name)) for name in row] for row in layout.rows]
    # Every slot in a row is as wide as the row's widest box plus a space.
    slots = [max((len(box[0]) for _, box in row if box), default=0) + 1 for row in drawn]
    width = max(_MIN_WIDTH, *(slot * len(row) + 1 for slot, row in zip(slots, drawn)))
    grid = [[" "] * width for _ in range(3 if layout.arms else 1)]
    arms = []  # (row of the box's top edge, column) for each device on an arm
    for row in drawn:
        top = len(grid)
        height = max((len(box) for _, box in row), default=0)
        grid += [[" "] * width for _ in range(height + 1)]
        for n, (name, box) in enumerate(row):
            for i, text in enumerate(box):
                start = round((width * (2 * n + 1) / len(row) - len(text)) / 2)
                grid[top + i][start : start + len(text)] = text
            if name in layout.arms:
                arms.append((top, start + len(box[0]) // 2 - 1))
    for bottom, column in arms:
        for y in range(1, bottom):
            # An arm passes behind any device between it and the back.
            if grid[y][column : column + 2] == [" ", " "]:
                grid[y][column : column + 2] = "||"
        grid[0][column - 1 : column + 2] = "(o)"
    return "\n".join(
        [
            f"+{' back '.center(width, '-')}+",
            *(f"|{''.join(line)}|" for line in grid[:-1]),  # the front row sits at the edge
            f"+{' you stand here '.center(width, '-')}+",
        ]
    )


def _box(name: str) -> list[str]:
    if not name:
        return []
    words = textwrap.wrap(name, _NAME_WIDTH)
    inner = max(map(len, words))
    edge = f"+{'-' * (inner + 2)}+"
    return [edge, *(f"| {word.center(inner)} |" for word in words), edge]


def _name(where: str, value: str, names: dict[str, str]) -> str:
    """A device's name for a slug; free text needs a capital letter or a space."""
    if value in names:
        return names[value]
    if value == value.lower() and " " not in value:
        raise TableError(f"{where}: unknown device {value!r}; free text needs a capital letter or a space")
    return value
