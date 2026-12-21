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

Then play the Digitakt. `aseqdump` counts channels from 0, so its **9** means MIDI channel **10**.

| You do | You see |
|---|---|
| Turn the filter **FREQ** knob | Control change **CC74** |
| Turn the filter envelope depth knob | **CC77** |
| Press a [TRIG] key, or let the sequencer play a trig | Note on and note off, velocity 100, with the note number = **track number − 1** (track 3 sends note 2) |
| Nothing | An empty SysEx message (`F0 F7`) now and then |

**Audio tracks don't send their pitch.** In CHROMATIC mode every key on track 3 still sent note 2. The number names the track, the same way incoming notes 0–7 trigger tracks 1–8. To play a melody on another synth, use a **MIDI track** (A–H): its notes go out on the channel set by **CHAN** on its SRC page.

> **Check:** the table comes from captures on a Digitakt over USB, not from the manual, which only lists what the Digitakt receives. Channel 10 is most likely the **AUTO CHANNEL** ([SETTINGS] → MIDI CONFIG → CHANNELS). If your numbers differ, compare those settings.

---

*Source: Elektron Digitakt User Manual, OS 1.54. Sections 6.8, 8.4, 8.5.1, 15.5.1–15.5.3, 15.9.1 and Appendix B.4. MIDI captures with `aseqdump` over USB, December 2026.*
