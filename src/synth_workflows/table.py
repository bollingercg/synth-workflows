"""The gear table as an ASCII map, drawn from ``table.toml``.

``rows`` lists the devices left to right, one list per row, back of the table
first. Each row is spread evenly over the same width, so a lone device sits in
the centre. Devices listed under ``arms`` are drawn hanging from a mount at the
back of the table. The map is not to scale.
"""

from __future__ import annotations

import textwrap
import tomllib
from dataclasses import dataclass
from pathlib import Path

TITLE = "Table layout"
_MIN_WIDTH = 41
_NAME_WIDTH = 12  # longer names wrap onto more lines


class TableError(ValueError):
    """A table file that can't be drawn."""


@dataclass(frozen=True)
class Table:
    rows: tuple[tuple[str, ...], ...]  # device names, "" for a gap
    arms: frozenset[str] = frozenset()  # names of the devices on arms


def load_table(path: Path, names: dict[str, str]) -> Table | None:
    """The table in ``path``, or None without a file. ``names`` maps slugs to names."""
    if not path.is_file():
        return None
    raw = tomllib.loads(path.read_text(encoding="utf-8"))
    rows = raw.get("rows")
    if (
        not isinstance(rows, list)
        or not all(isinstance(r, list) and all(isinstance(c, str) for c in r) for r in rows)
        or not any(c for r in rows for c in r)
    ):
        raise TableError(f"{path.name}: 'rows' must be lists of device names, with at least one device")
    placed = [_name(path.name, cell, names) for row in rows for cell in row if cell]
    for name in placed:
        if placed.count(name) > 1:
            raise TableError(f"{path.name}: {name} is on the table twice")
    arms = frozenset(_name(path.name, value, names) for value in raw.get("arms", []))
    if arms - set(placed):
        raise TableError(f"{path.name}: on an arm but not in rows: {', '.join(sorted(arms - set(placed)))}")
    return Table(tuple(tuple(_name(path.name, c, names) if c else "" for c in row) for row in rows), arms)


def table_page(table: Table, devices: list[str]) -> str:
    """The map, then whichever of ``devices`` are not on it."""
    placed = {name for row in table.rows for name in row}
    missing = [name for name in devices if name not in placed]
    page = f"# {TITLE}\n\nSeen from where you stand. Not to scale.\n\n```\n{draw(table)}\n```\n"
    if table.arms:
        page += "\n`(o)` and `||` mark an adjustable arm attached near the back of the table.\n"
    if missing:
        page += "\n## Not placed yet\n\n" + "\n".join(f"- {name}" for name in missing) + "\n"
    return page


def draw(table: Table) -> str:
    """The table's outline with a labelled box for each device, in plain ASCII."""
    drawn = [[(name, _box(name)) for name in row] for row in table.rows]
    # Every slot in a row is as wide as the row's widest box plus a space.
    slots = [max((len(box[0]) for _, box in row if box), default=0) + 1 for row in drawn]
    width = max(_MIN_WIDTH, *(slot * len(row) + 1 for slot, row in zip(slots, drawn)))
    grid = [[" "] * width for _ in range(3 if table.arms else 1)]
    arms = []  # (row of the box's top edge, column) for each device on an arm
    for row in drawn:
        top = len(grid)
        height = max((len(box) for _, box in row), default=0)
        grid += [[" "] * width for _ in range(height + 1)]
        for n, (name, box) in enumerate(row):
            for i, text in enumerate(box):
                start = round((width * (2 * n + 1) / len(row) - len(text)) / 2)
                grid[top + i][start : start + len(text)] = text
            if name in table.arms:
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


def _name(file: str, value: str, names: dict[str, str]) -> str:
    """A device's name for a slug; free text needs a capital letter or a space."""
    if value in names:
        return names[value]
    if value == value.lower() and " " not in value:
        raise TableError(f"{file}: unknown device {value!r}; free text needs a capital letter or a space")
    return value
