from pathlib import Path

from synth_workflows.glossary import link_terms, load_glossary

GLOSSARY = """# Demo

Words used here.

## Sequencers

**Trig**:
An Elektron step that holds a note.
_Avoid_: hit, event

**Parameter lock**:
A setting stored on one trig.

## Rhythm

**Step**:
One slot in a pattern.
"""


def terms(tmp_path):
    path = tmp_path / "GLOSSARY.md"
    path.write_text(GLOSSARY)
    return load_glossary(path)


def test_load_reads_groups_terms_and_avoid_lines(tmp_path):
    loaded = terms(tmp_path)
    assert [(t.group, t.name, t.slug) for t in loaded] == [
        ("Sequencers", "Trig", "trig"),
        ("Sequencers", "Parameter lock", "parameter-lock"),
        ("Rhythm", "Step", "step"),
    ]
    assert loaded[0].definition == "An Elektron step that holds a note."
    assert loaded[0].avoid == "hit, event"
    assert loaded[1].avoid == ""


def test_missing_glossary_is_empty(tmp_path):
    assert load_glossary(tmp_path / "nope.md") == []


def test_links_first_use_of_each_term_only(tmp_path):
    md = "Place trigs on steps 1 and 5. Each trig plays.\n\nA parameter lock changes one step.\n"
    out = link_terms(md, terms(tmp_path), lambda slug: f"g:{slug}")
    assert out == (
        "Place [trigs](g:trig) on [steps](g:step) 1 and 5. Each trig plays.\n\n"
        "A [parameter lock](g:parameter-lock) changes one step.\n"
    )


def test_skips_headings_code_links_and_partial_words(tmp_path):
    md = (
        "# Trig basics\n\n"
        "```text\ntrig step\n```\n\n"
        "See [the trig page](x.html) and `STEP` keys. Steppers and trigger.\n\n"
        "Now a Trig.\n"
    )
    out = link_terms(md, terms(tmp_path), lambda slug: f"g:{slug}")
    assert out.startswith("# Trig basics\n\n```text\ntrig step\n```\n\n")
    assert "Steppers and trigger." in out  # whole words only
    assert out.endswith("Now a [Trig](g:trig).\n")
    assert "(g:step)" not in out  # code, inline code and partial words never link


def test_key_labels_in_brackets_are_not_linked(tmp_path):
    out = link_terms("Hold **[TRIG]**, then place a trig.\n", terms(tmp_path), lambda s: f"g:{s}")
    assert out == "Hold **[TRIG]**, then place a [trig](g:trig).\n"
