"""Play a groove on a device over MIDI, through ALSA's ``aplaymidi``.

The beat is sent as a MIDI file on standard input, holding only note on and
note off messages: no start, clock, program change or SysEx, so nothing on the
device is started, switched or edited. ALSA times the notes in the kernel, which
keeps them steady while the app draws, even on a small Raspberry Pi. It also
needs no Python MIDI library: ``aplaymidi`` is in the ``alsa-utils`` package.
"""

from __future__ import annotations

import subprocess
from dataclasses import dataclass

TICKS = 480  # per quarter note
MINUTES = 10  # longest a beat plays before it stops by itself
VELOCITY = {"x": 100, "X": 127}


class BeatError(RuntimeError):
    """The beat can't be played; the message says what to do about it."""


@dataclass(frozen=True)
class Beat:
    name: str
    device: str
    port: str  # ALSA client name, as `aconnect -l` shows it
    channel: int  # 1-16
    bpm: int
    step: int  # 16 for 16th notes, 8 for eighths
    lanes: tuple[tuple[int, str], ...]  # (track, pattern); track n is note n - 1

    def midi_file(self) -> bytes:
        """The groove repeated for about MINUTES, as a standard MIDI file."""
        step = TICKS * 4 // self.step
        length = len(self.lanes[0][1])
        repeats = MINUTES * self.bpm * TICKS // (length * step)
        events = []
        for start in range(0, repeats * length * step, length * step):
            for track, pattern in self.lanes:
                for i, cell in enumerate(pattern):
                    if cell in VELOCITY:
                        at = start + i * step
                        events.append((at, self._note(0x90, track, VELOCITY[cell])))
                        events.append((at + step // 2, self._note(0x80, track, 0)))
        events.sort()
        return _midi_file(self.bpm, events)

    def silence(self) -> bytes:
        """A note off for every track, in case the beat stops in the middle of a note."""
        return _midi_file(self.bpm, [(0, self._note(0x80, track, 0)) for track, _ in self.lanes])

    def _note(self, status: int, track: int, velocity: int) -> bytes:
        return bytes([status | (self.channel - 1), track - 1, velocity])


class Player:
    """Plays one beat at a time."""

    def __init__(self) -> None:
        self._process: subprocess.Popen[bytes] | None = None
        self._beat: Beat | None = None

    @property
    def playing(self) -> bool:
        return self._process is not None and self._process.poll() is None

    def play(self, beat: Beat) -> None:
        self.stop()
        if beat.port not in _run(["-l"]):
            raise BeatError(f"{beat.device} not found. Is it on and connected by USB?")
        process = subprocess.Popen(
            ["aplaymidi", "-p", beat.port, "-"],
            stdin=subprocess.PIPE,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        self._process, self._beat = process, beat
        try:
            with process.stdin as pipe:
                pipe.write(beat.midi_file())
        except BrokenPipeError:
            pass  # it has already exited, which the check below reports
        try:
            process.wait(0.2)
        except subprocess.TimeoutExpired:
            return  # still running, so it is playing
        raise BeatError(f"Could not send MIDI to the {beat.device}.")

    def stop(self) -> None:
        if self.playing:
            self._process.terminate()
            self._process.wait()
            try:
                _run(["-d", "0", "-p", self._beat.port, "-"], self._beat.silence())
            except BeatError:
                pass  # unplugged while playing: nothing left to silence
        self._process = None


def _run(args: list[str], stdin: bytes = b"") -> str:
    try:
        done = subprocess.run(["aplaymidi", *args], input=stdin, capture_output=True, timeout=5)
    except FileNotFoundError:
        raise BeatError("Playing needs aplaymidi. Install the alsa-utils package.") from None
    except subprocess.TimeoutExpired:
        raise BeatError("aplaymidi did not answer.") from None
    if done.returncode:
        lines = done.stderr.decode(errors="replace").strip().splitlines()
        raise BeatError(lines[-1] if lines else "aplaymidi failed.")  # ALSA's own trace comes first
    return done.stdout.decode(errors="replace")


def _midi_file(bpm: int, events: list[tuple[int, bytes]]) -> bytes:
    track = b"\x00\xff\x51\x03" + (60_000_000 // bpm).to_bytes(3, "big")
    now = 0
    for at, message in events:
        track += _varlen(at - now) + message
        now = at
    track += b"\x00\xff\x2f\x00"
    header = b"MThd" + (6).to_bytes(4, "big") + b"\x00\x00\x00\x01" + TICKS.to_bytes(2, "big")
    return header + b"MTrk" + len(track).to_bytes(4, "big") + track


def _varlen(value: int) -> bytes:
    out = [value & 0x7F]
    while value := value >> 7:
        out.append(value & 0x7F | 0x80)
    return bytes(reversed(out))
