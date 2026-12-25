import os
import time
from pathlib import Path

import pytest

from synth_workflows.app import WorkflowsApp
from synth_workflows.beat import TICKS, BeatError, Player
from synth_workflows.catalog import load_catalog
from synth_workflows.grooves import GrooveError, load_grooves

INSTRUMENTS = Path(__file__).resolve().parents[1] / "instruments"

# Stands in for aplaymidi: lists a port, and keeps what it was sent. A long
# file plays until it is stopped, like the real one.
FAKE = """#!/bin/sh
here=$(dirname "$0")
if [ "$1" = -l ]; then cat "$here/ports"; exit; fi
echo "$@" >> "$here/calls"
if [ "$1" = -d ]; then cat > "$here/silence.mid"; exit; fi
cat > "$here/beat.mid"
[ -e "$here/refuse" ] && exit 1
exec sleep 30
"""


@pytest.fixture
def midi(tmp_path, monkeypatch):
    folder = tmp_path / "bin"
    folder.mkdir()
    (folder / "aplaymidi").write_text(FAKE)
    (folder / "aplaymidi").chmod(0o755)
    (folder / "ports").write_text(" 20:0    Elektron Digitakt                Elektron Digitakt MIDI 1\n")
    monkeypatch.setenv("PATH", f"{folder}{os.pathsep}{os.environ['PATH']}")
    return folder


def page(device, slug):
    return next(w for d in load_catalog(INSTRUMENTS) if d.slug == device for w in d.workflows if w.slug == slug)


def ska():
    return page("digitakt", "02-ska-4-bar").beat


def messages(data):
    """(tick, status, note, velocity) for every message; fails on anything but notes and tempo."""
    assert data[:14] == b"MThd\0\0\0\6\0\0\0\1" + TICKS.to_bytes(2, "big")
    assert data[14:18] == b"MTrk" and int.from_bytes(data[18:22], "big") == len(data) - 22
    out, i, now = [], 22, 0
    while True:
        delta = 0
        while True:
            byte = data[i]
            i += 1
            delta = delta << 7 | byte & 0x7F
            if byte < 0x80:
                break
        now += delta
        if data[i] == 0xFF:
            kind, size = data[i + 1], data[i + 2]
            if kind == 0x2F:
                assert i + 3 == len(data)
                return out
            assert kind == 0x51
            i += 3 + size
        else:
            assert data[i] & 0xF0 in (0x80, 0x90)
            out.append((now, *data[i : i + 3]))
            i += 3


def test_ska_bar_is_sent_as_track_notes_on_the_auto_channel():
    sent = messages(ska().midi_file())
    sixteenth, bar = TICKS // 4, TICKS * 4
    hits = [(at // sixteenth, note) for at, status, note, _ in sent if status == 0x99 and at < bar]
    kick, snare, hat = 0, 1, 2
    assert sorted(hits) == [
        (0, kick), (2, hat), (4, snare), (6, hat), (8, kick), (10, hat), (12, snare), (14, hat),
    ]
    assert {status for _, status, _, _ in sent} == {0x99, 0x89}
    # The second bar repeats the first, and every note ends.
    second = [(at // sixteenth - 16, n) for at, s, n, _ in sent if s == 0x99 and bar <= at < 2 * bar]
    assert sorted(second) == sorted(hits)
    assert len([m for m in sent if m[1] == 0x99]) == len([m for m in sent if m[1] == 0x89])


def test_tempo_is_140():
    assert b"\xff\x51\x03" + (60_000_000 // 140).to_bytes(3, "big") in ska().midi_file()


def test_only_pages_with_a_playable_groove_have_a_beat():
    assert page("grooves", "ska").beat == ska()
    assert page("octatrack-mk2", "02-ska-4-bar").beat == ska()
    assert page("digitakt", "01-clear-bank").beat is None
    assert page("digitakt", "03-merseybeat-4-bar").beat is None


def test_stop_ends_playback_and_every_note(midi):
    player = Player()
    player.play(ska())
    assert player.playing
    assert messages((midi / "beat.mid").read_bytes())
    player.stop()
    assert not player.playing
    assert {(s, n) for _, s, n, _ in messages((midi / "silence.mid").read_bytes())} == {
        (0x89, 0), (0x89, 1), (0x89, 2),
    }
    assert (midi / "calls").read_text().splitlines() == [
        "-p Elektron Digitakt -",
        "-d 0 -p Elektron Digitakt -",
    ]


def test_problems_are_explained(midi, monkeypatch):
    (midi / "refuse").touch()
    with pytest.raises(BeatError, match="Could not send MIDI"):
        Player().play(ska())
    (midi / "ports").write_text(" 14:0    Midi Through\n")
    with pytest.raises(BeatError, match="Digitakt not found"):
        Player().play(ska())
    monkeypatch.setenv("PATH", "")
    with pytest.raises(BeatError, match="alsa-utils"):
        Player().play(ska())


def test_play_tracks_are_checked(tmp_path):
    groove = 'name = "G"\n[lanes]\nkick = "x..............."\n[play]\ndevice = "digitakt"\nbpm = 120\n'
    for tracks in ("{ kick = 9 }", "{ snare = 1 }"):
        (tmp_path / "g.toml").write_text(groove + f"tracks = {tracks}\n")
        with pytest.raises(GrooveError, match="tracks"):
            load_grooves(tmp_path)


@pytest.mark.parametrize("wall", [True, False])
async def test_b_plays_and_stops_and_quitting_stops(midi, wall):
    app = WorkflowsApp(INSTRUMENTS, wall=wall)
    async with app.run_test(size=(100, 30)) as pilot:
        app.open_workflow(page("digitakt", "01-clear-bank"))
        await pilot.pause()
        await pilot.press("b")
        assert not app.player.playing  # no beat on this page

        app.open_workflow(page("digitakt", "02-ska-4-bar"))
        await pilot.pause()
        await pilot.press("b")
        assert app.player.playing
        await pilot.press("b")
        assert not app.player.playing
        await pilot.press("b")
        process = app.player._process
        assert app.player.playing
    time.sleep(0.05)
    assert process.poll() is not None
