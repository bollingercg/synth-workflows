# Connect to the computer by USB

The Digitakt is a **class compliant** USB device: Linux sees it with no driver, as a MIDI port and, if you choose, as an audio device. One USB cable then carries MIDI both ways, so Bitwig, `aconnect` and other programs can play it, follow it, or watch what it sends.

## 1. Choose what goes over USB

1. Connect the Digitakt to the computer with the USB cable.
2. **[SETTINGS] → SYSTEM → USB CONFIG:**
   - **USB MIDI** for MIDI only.
   - **USB AUDIO/MIDI** to also record the Digitakt's audio on the computer.

## 2. Check the port

```bash
aconnect -l
```

Look for the client **Elektron Digitakt** with the port **Elektron Digitakt MIDI 1**. Use those names with `aconnect`, for example `aconnect "ROLI Piano" "Elektron Digitakt"`. With USB AUDIO/MIDI, `arecord -l` also lists the Digitakt as a sound card.

## 3. Let it send MIDI

The Digitakt sends nothing over USB until you allow it.

1. **[SETTINGS] → MIDI CONFIG → PORT CONFIG:**
   - **OUTPUT TO:** **USB**, or **MIDI+USB** to keep the MIDI OUT port too.
   - **PARAM OUTPUT:** **CC**, so knobs send control changes rather than NRPN.
   - **ENCODER DEST:** **INT + EXT**, so the knobs send MIDI.
   - **TRIG KEY DEST:** **INT + EXT**, so the [TRIG] keys send MIDI.
2. For clock and start/stop: **[SETTINGS] → MIDI CONFIG → SYNC**, turn on **CLOCK SEND** and **TRANSPORT SEND**. Leave them off when another device, such as the Octatrack, is the master clock.

## 4. Watch what it sends

```bash
aseqdump -p "Elektron Digitakt"
```

Then play the Digitakt. Knobs and trig presses arrive on the **AUTO CHANNEL** ([SETTINGS] → MIDI CONFIG → CHANNELS), set to **10** on this Digitakt. `aseqdump` counts channels from 0, so it shows channel 10 as **9**.

| You do | You see |
|---|---|
| Turn the filter **FREQ** knob | Control change **CC74** |
| Turn the filter envelope depth knob | **CC77** |
| Press a [TRIG] key, or let the sequencer play a trig | Note on and note off on the AUTO CHANNEL, velocity 100, with a fixed note for the track: audio tracks 1–8 send notes 0–7 (track 3 sends note 2), MIDI tracks A–H send notes 8–15 |
| Play a key on a **MIDI track**, in CHROMATIC or normal mode | The same track note on the AUTO CHANNEL, **plus** the real pitch on the track's **CHAN** (E4 sends note 64; in normal mode, the track's set note) |
| Nothing | An empty SysEx message (`F0 F7`) now and then |

**Audio tracks don't send their pitch.** In CHROMATIC mode every key on track 3 still sent note 2. The number names the track, the same way incoming notes 0–7 trigger tracks 1–8. To play a melody on another synth, use a **MIDI track** (A–H): its pitches go out on the channel set by **CHAN** on its SRC page. Set the other synth to that channel, not to the AUTO CHANNEL.

> **Check:** the table comes from captures on a Digitakt over USB, not from the manual, which only lists what the Digitakt receives. All 16 track notes and two MIDI tracks' channels (A on 1, H on 2) were seen. The empty SysEx messages aren't documented: they look like a keep-alive and can be ignored.

---

*Source: Elektron Digitakt User Manual, OS 1.54. Sections 6.8, 8.4, 8.5.1, 15.5.1–15.5.3, 15.9.1 and Appendix B.4. MIDI captures with `aseqdump` over USB, December 2026.*
