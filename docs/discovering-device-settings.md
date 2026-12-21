# Discovering device settings

How the facts in the workflows and routings were found, and how to find them for a new device. The README rule still applies: a fact comes from the maker's manual and is cited, and anything the manual doesn't confirm is marked **Check:**. This guide covers the second source, **the device itself**, used to confirm what the manual says or to fill in what it leaves out, such as what a device *sends*.

## Principles

1. **Manual first.** Read the manual's section before touching the device, so a capture tests a specific claim. The text versions of the manuals in `manuals/` are searchable: `pdftotext -layout manuals/<device>.pdf -`.
2. **Read, don't change.** Every method here only reads: capture tools listen, and storage is mounted read-only. A setting is only changed on the device, by its owner, to make it send something.
3. **One question per capture.** Decide what result would confirm or disprove the claim before capturing. Example: "in CHROMATIC mode, a rising run should give rising note numbers". When a result surprises you, change one thing and capture again.
4. **Record how you know.** Name the method in the workflow's source line ("MIDI captures with `aseqdump` over USB, December 2026"). Keep a **Check:** note for anything inferred rather than seen.
5. **Undo side effects.** Put back anything a test changes on the computer, such as the default audio output, and say so in the page if it can catch readers out.

## Step 1: what does the USB port offer?

```bash
lsusb | grep -i <maker>            # is it connected at all?
aconnect -l                         # MIDI ports (ALSA sequencer)
arecord -l; aplay -l                # audio in and out
lsblk -o NAME,SIZE,FSTYPE,LABEL,MODEL   # storage
```

A device's USB port does one or more of three jobs. The answer decides which section below applies.

| USB shows up as | Example | Method |
|---|---|---|
| MIDI port | Digitakt (USB MIDI or USB AUDIO/MIDI mode) | [MIDI captures](#midi-captures) |
| Sound card | Digitakt (USB AUDIO/MIDI mode) | [Audio tests](#audio-tests) |
| Storage only | Octatrack MKII (USB DISK MODE) | [Reading project files](#reading-project-files) |
| Nothing useful | DIN-only gear such as the microKORG | [Reading the screen](#reading-the-screen) |

**Limit:** a device doesn't pass its DIN MIDI input on to USB. So a USB cable to the Digitakt can't show what the Octatrack sends it over DIN. Settings for a DIN link come from the sending device's screen or files.

## MIDI captures

`aseqdump` prints every MIDI message from a port. Capture for a fixed time while the owner plays, and save to a file:

```bash
timeout 30 aseqdump -p "Elektron Digitakt" > capture.txt
```

Use the port's **client name** from `aconnect -l`. The number (such as `20:0`) can change between plug-ins.

Summarise a capture by message type and channel, then list the notes in order:

```bash
grep -v "Waiting\|Source" capture.txt | awk '{$1=""; print}' \
  | sed -E 's/, (value|velocity|note) -?[0-9]+//g' | sort | uniq -c | sort -rn
grep "Note on" capture.txt | grep -v "velocity 0" \
  | awk '{gsub(",",""); print $4":"$6}' | tr '\n' ' '
```

**Read the results with care:**

- **`aseqdump` counts channels from 0.** It shows MIDI channel 10 as **9**.
- **A device sends nothing until allowed.** Set its MIDI output options first (on the Digitakt, see the table below), or an empty capture proves nothing.
- **A note-off without a note-on** means a note was already held when the capture started. A note-on without a note-off means a key was still held when it stopped.
- **Empty SysEx (`F0 F7`)** arriving now and then from Elektron devices is most likely a keep-alive, and can be ignored.

## Audio tests

**Device → computer (recording):**

```bash
pactl list short sources | grep -i <device>
pw-record --target <source name> test.wav      # Ctrl + C to stop
```

Measure the result with Python's `wave` module: per-second peak level in dBFS (decibels below full scale). Silence near −90 dBFS means a clean cable; sound only while the owner plays confirms the path.

**Computer → device (playback):** play a short, clearly audible test sound to the device's sink and ask the owner whether they heard it:

```bash
pactl list short sinks | grep -i <device>
pw-play --target <sink name> test.wav
```

Start quiet (−20 dBFS) and go louder only if needed; −6 dBFS was clearly audible on the Digitakt.

**Afterwards,** check `pactl get-default-sink`. A newly connected device can become the computer's default output. Set it back with `pactl set-default-sink <name>`.

## Reading project files

Devices whose USB port is storage only keep their settings in files on their memory card.

1. On the device, enter its USB disk mode. Stop playback and save first: the device can't play in disk mode.
2. The desktop mounts the card read-write automatically. Remount it **read-only** before reading:

   ```bash
   udisksctl unmount -b /dev/sda1
   udisksctl mount -b /dev/sda1 -o ro
   ```

3. Find the most recently saved project. Its file date is the best clue to which project is in use; confirm with the owner.

   ```bash
   find /run/media/$USER/<LABEL> -name project.work -printf "%TF %p\n" | sort -r
   ```

4. Read plain-text files directly. Compare the same setting across several projects to work out what a stored number means (see the Octatrack's decoding notes below).
5. **Unmount and power off before the owner leaves disk mode**, or the card can be damaged:

   ```bash
   udisksctl unmount -b /dev/sda1
   udisksctl power-off -b /dev/sda
   ```

## Reading the screen

Some settings are only practical to read on the device: per-track settings stored in binary files, or anything on a device with no useful USB port. Ask the owner for the exact menu path and value. They're the reference for checking any file you decode.

## Device notes

### Elektron Digitakt (original)

USB is a MIDI port, and also a sound card in USB AUDIO/MIDI mode. Workflow: *Connect to the computer by USB*.

| What | Where |
|---|---|
| What goes over USB | [SETTINGS] → SYSTEM → USB CONFIG (USB MIDI, USB AUDIO/MIDI) |
| Let it send MIDI | [SETTINGS] → MIDI CONFIG → PORT CONFIG: OUTPUT TO, PARAM OUTPUT = CC, ENCODER DEST and TRIG KEY DEST = INT + EXT |
| Clock and start/stop out | [SETTINGS] → MIDI CONFIG → SYNC: CLOCK SEND, TRANSPORT SEND |
| AUTO CHANNEL | [SETTINGS] → MIDI CONFIG → CHANNELS (10 on this unit) |
| A MIDI track's channel | the track's SRC page: CHAN |
| USB audio level | [SETTINGS] → AUDIO ROUTING: PRE/POST FADER (recording), USB TO MAIN (playback) |
| Port and device names | MIDI client **Elektron Digitakt**; PipeWire source **Elektron Digitakt Analog Stereo** |

Captures established: filter FREQ sends CC74; each track sends a fixed note on the AUTO CHANNEL (audio tracks 1–8 → notes 0–7, MIDI tracks A–H → 8–15), even in CHROMATIC mode; MIDI tracks also send the real pitch on their CHAN.

### Elektron Octatrack MKII

USB is storage only, with no MIDI and no audio (manual 8.5.1).

| What | Where |
|---|---|
| USB disk mode | [PROJ] → SYSTEM → USB DISK MODE → [YES] |
| Global MIDI settings | the card: `<set>/<project>/project.work`, plain text, `[SETTINGS]` section |
| A MIDI track's channel | on the device: [MIDI], then [TRACK n] and double-press [SRC] for NOTE SETUP: CHAN. In files, it's per part, in the binary `bank*.work` files (not decoded) |
| Clock and transport | on the device: [FUNC] + [MIDI], or [PROJ] → MIDI → SYNC; in `project.work`: `MIDI_CLOCK_SEND`, `MIDI_TRANSPORT_SEND` |

Decoding `project.work`, found by comparing nine projects:

| Key | Values seen | Meaning |
|---|---|---|
| `MIDI_TRIG_CH1`–`8` | 0–7, or −1 | audio tracks' TRIG CHANNEL, counted from 0 (0 = channel 1); −1 = OFF |
| `MIDI_AUTO_CHANNEL` | 10, or −1 | most likely counted from 0 too (10 = channel 11); −1 = OFF. **Check** |
| `MIDI_CLOCK_SEND` | 0, 2 | 0 = off, 2 = on; why 2 rather than 1 is unknown |
| `MIDI_TRANSPORT_SEND` | 0, 1 | off, on |
| `MIDI_AUDIO_TRK_NOTE_OUT` | 1, 3 | AUDIO NOTE OUT; most likely 1 = INT, 3 = INT+EXT. **Check** |
| `MIDI_SOFT_THRU` | 0 | off |

Found in December 2026: every MIDI track's CHAN is OFF, so the Octatrack sends clock and start/stop but no notes (see the DIN rig routing).

## Adding a new device

1. Add the manual to `manuals/` and read its MIDI, USB and sync sections.
2. Run [Step 1](#step-1-what-does-the-usb-port-offer) to see what its USB port offers.
3. Confirm each claim the workflows will rely on, one capture or test at a time.
4. Add a section under **Device notes** above: where each setting lives, names the computer sees, and what each test established.
5. In the workflow, cite the manual sections and the method, and keep a **Check:** note for anything only inferred.
