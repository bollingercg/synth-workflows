"""Drum grooves stored once and shown as step grids wherever a workflow asks.

Each groove is ``grooves/<slug>.toml`` with a ``[lanes]`` table: one text row
per drum, ``x`` for a hit, ``X`` for an accent and ``.`` for a rest. A workflow
includes one with a fenced block::

    ```groove
    <slug>
    ```

``expand`` swaps each block for a plain Markdown table, so the TUI, the site
and the PDF all show the grid without code of their own.
"""

from __future__ import annotations

import re
import tomllib
from dataclasses import dataclass
from pathlib import Path

HIT, ACCENT, REST = "●", "◉", "·"
_CELL = {"x": HIT, "X": ACCENT, ".": REST}
_COUNTS = {4: ["{n}", "e", "&", "a"], 2: ["{n}", "&"], 3: ["{n}", "&", "a"], 1: ["{n}"]}
_BLOCK = re.compile(r"^```groove\n(.+?)\n```$", re.MULTILINE)


class GrooveError(ValueError):
    """A groove file or a groove block that can't be used."""


@dataclass(frozen=True)
class Groove:
    slug: str
    name: str
    lanes: dict[str, str]
    steps_per_beat: int = 4
    beats_per_bar: int = 4
    bpm: str = ""
    notes: str = ""
    source: str = ""

    @property
    def bar_length(self) -> int:
        return self.steps_per_beat * self.beats_per_bar

    def grid(self) -> str:
        """The lanes as a monospaced text block, one row of steps per drum.

        A code block rather than a table: a 17-column table is too wide for
        the TUI's workflow pane, which drops cells it can't fit.
        """
        bars = len(next(iter(self.lanes.values()))) // self.bar_length
        label_width = max(len(lane) for lane in [*self.lanes, "Bar 1"]) + 2
        counts = "  ".join(
            " ".join(label.format(n=beat + 1) for label in _COUNTS[self.steps_per_beat])
            for beat in range(self.beats_per_bar)
        )
        lines = []
        for bar in range(bars):
            lo = bar * self.bar_length
            label = f"Bar {bar + 1}" if bars > 1 else "count"
            if bar:
                lines.append("")
            lines.append(label.ljust(label_width) + counts)
            for lane, pattern in self.lanes.items():
                steps = pattern[lo : lo + self.bar_length]
                beats = [
                    " ".join(_CELL[c] for c in steps[i : i + self.steps_per_beat])
                    for i in range(0, self.bar_length, self.steps_per_beat)
                ]
                lines.append(lane.ljust(label_width) + "  ".join(beats))
        return "```\n" + "\n".join(lines) + "\n```"

    def page(self) -> str:
        """A full page for the Grooves section."""
        parts = [f"# {self.name}"]
        if self.notes:
            parts.append(self.notes)
        if self.bpm:
            parts.append(f"**Tempo:** {self.bpm} BPM")
        parts.append(self.grid())
        parts.append(f"{HIT} hit, {ACCENT} accent, {REST} rest. Each column is one step.")
        if self.source:
            parts.append(f"*Source: {self.source}.*")
        return "\n\n".join(parts) + "\n"


def load_grooves(folder: Path) -> dict[str, Groove]:
    """Every groove in ``folder``, by slug. A missing folder means no grooves."""
    if not folder.is_dir():
        return {}
    grooves = {}
    for path in sorted(folder.glob("*.toml")):
        meta = tomllib.loads(path.read_text(encoding="utf-8"))
        groove = Groove(
            slug=path.stem,
            name=meta["name"],
            lanes={k: v.replace(" ", "") for k, v in meta.get("lanes", {}).items()},
            steps_per_beat=meta.get("steps_per_beat", 4),
            beats_per_bar=meta.get("beats_per_bar", 4),
            bpm=str(meta.get("bpm", "")),
            notes=meta.get("notes", "").strip(),
            source=meta.get("source", ""),
        )
        _check(groove)
        grooves[groove.slug] = groove
    return grooves


def expand(markdown: str, grooves: dict[str, Groove]) -> str:
    """Replace every groove block with that groove's grid."""

    def grid(match: re.Match) -> str:
        slug = match.group(1).strip()
        if slug not in grooves:
            raise GrooveError(f"unknown groove {slug!r}")
        return grooves[slug].grid()

    return _BLOCK.sub(grid, markdown)


def _check(groove: Groove) -> None:
    if groove.steps_per_beat not in _COUNTS:
        raise GrooveError(f"{groove.slug}: steps_per_beat must be 1, 2, 3 or 4")
    if not groove.lanes:
        raise GrooveError(f"{groove.slug}: no lanes")
    lengths = {len(p) for p in groove.lanes.values()}
    if len(lengths) != 1 or lengths.pop() % groove.bar_length:
        raise GrooveError(
            f"{groove.slug}: every lane must be the same whole number of "
            f"{groove.bar_length}-step bars"
        )
    for lane, pattern in groove.lanes.items():
        if set(pattern) - set(_CELL):
            raise GrooveError(f"{groove.slug}: lane {lane!r} may only use x, X and .")
