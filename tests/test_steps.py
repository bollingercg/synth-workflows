import re
from pathlib import Path

from synth_workflows.catalog import load_catalog
from synth_workflows.steps import Link, page_links, split_steps

INSTRUMENTS = Path(__file__).resolve().parents[1] / "instruments"

PAGE = """\
# Title

Intro.

## 1. Load

For each track:

1. Press **[SRC]**.
2. Pick a sample:
   - kick
   - snare

> **Check:** the slot.

## 2. Play

1. Press **[PLAY]**.

---

*Source: the manual.*
"""


def test_each_numbered_item_is_a_card_with_its_place_and_section():
    cards = split_steps(PAGE)
    assert [(c.kind, c.section, c.number, c.total) for c in cards] == [
        ("note", "", 0, 0),
        ("step", "1. Load", 1, 2),
        ("step", "1. Load", 2, 2),
        ("note", "1. Load", 0, 0),
        ("step", "2. Play", 1, 1),
    ]
    assert cards[2].body.endswith("Pick a sample:\n- kick\n- snare")


def test_a_line_introducing_a_list_is_repeated_on_every_step():
    steps = [c for c in split_steps(PAGE) if c.section == "1. Load" and c.kind == "step"]
    assert all(c.body.startswith("For each track:\n\n") for c in steps)


def test_wiring_keeps_its_list_as_a_fallback():
    markdown = "# R\n\n```\nA\n└─ USB · notes ─▶ B\n```\n\n- A → B: USB · notes\n"
    (card,) = split_steps(markdown)
    assert card.kind == "wiring"
    assert card.fallback == "- A → B: USB · notes"
    assert card.diagram_width == len("└─ USB · notes ─▶ B")


def test_no_text_of_any_real_page_is_lost():
    def letters(text: str) -> str:
        return re.sub(r"[^\w●◉·─]+", "", text)

    for device in load_catalog(INSTRUMENTS):
        for workflow in device.workflows:
            shown = letters("".join(c.body + c.fallback for c in split_steps(workflow.markdown)))
            for line in workflow.markdown.splitlines():
                if line.startswith(("#", "*Source:", "```", "---")):
                    continue
                line = re.sub(r"^\s*\d+[.)]\s+", "", line)
                assert letters(line) in shown, f"{device.slug}/{workflow.slug}: {line}"


def test_page_links_lists_each_app_link_once():
    markdown = "[Trig](term:trig) and [trigs](term:trig), [web](https://example.com), [Ska](wf:grooves/ska)"
    assert page_links(markdown) == [Link("Trig", "term:trig"), Link("Ska", "wf:grooves/ska")]
