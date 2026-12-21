# Skank into the Digitakt

Play the keys skank from the 4-bar, 140 BPM ska loop live on the ROLI Piano, and record it into the **Digitakt**: a chord on every "and", **I – IV – V – I** (C, F, G, C), one chord per bar.

**The catch:** each Digitakt (original) audio track plays **one sample at a time**. So the skank uses a **single sample of a chord stab**. Play one key, and the Digitakt pitches the whole stab to that note. C, F and G give the three chords.

For real three-note chords, send the piano to the **minilogue** instead (see the end).

## 1. Route the piano to the Digitakt

**Through the computer (both on USB):**

```routing
roli-piano-to-digitakt-via-computer
```

1. Plug both into the computer.
2. List the ports with `aconnect -l`, then connect them, using the names it shows:

   ```bash
   aconnect "ROLI Piano" "Elektron Digitakt"
   ```

   > **Check:** **Elektron Digitakt** is the Digitakt's real client name (see *Connect to the computer by USB*). The piano's name is an example: copy it from `aconnect -l`.

**Or directly:** piano **MIDI Out** → Digitakt **MIDI IN**.

```routing
roli-piano-to-digitakt
```

## 2. Set up the Digitakt to listen

1. **[SETTINGS] → MIDI CONFIG → PORT CONFIG → INPUT FROM:** **USB** (computer route) or **MIDI** (direct), or **MIDI+USB**.
2. **[SETTINGS] → MIDI CONFIG → PORT CONFIG → RECEIVE NOTES:** on.
3. **[SETTINGS] → MIDI CONFIG → CHANNELS → AUTO CHANNEL:** the same channel the piano sends on. The auto channel always plays the **active track**.
4. Make sure the piano is in its single-channel (non-MPE) mode. See *Connect as a MIDI controller*.

## 3. Load a chord stab

1. Pick an empty audio track, for example **T6**, and press its key so it's the active track.
2. Load a chord-stab or organ-stab sample onto it.
3. On the AMP page, shorten **DECAY** so each stab stops quickly.

> **Check:** the factory sample names aren't listed in the manual. Look for "chord", "stab" or "organ" in the Digitakt's sample browser. Any short major-chord sample in C works.

Play the piano: **C** gives the stab as recorded, **F** is 5 semitones up, **G** is 7.

## 4. Record the skank

1. Set the tempo to **140** and the pattern length to **4 bars** (64 steps), as in the Digitakt's *Make a 4-bar ska song*.
2. Hold **[RECORD]** and press **[PLAY]**. Live recording starts, and notes snap to the nearest step.
3. Play a stab on every "and": **C** four times in bar 1, **F** in bar 2, **G** in bar 3, **C** in bar 4.
4. Press **[PLAY]** to stop recording.
5. Save the pattern as usual.

## Other way: real chords on the minilogue

Send the piano to the minilogue's **MIDI In**, and play full triads (C–E–G, F–A–C, G–B–D) on every "and". The minilogue's 4 voices play all three notes.

```routing
roli-piano-to-minilogue
```

---

*Source: Elektron Digitakt User Manual OS 1.54, sections 8.6, 10.2.3 and 15.5.2–15.5.3. ROLI Piano FAQs, roli.com.*
