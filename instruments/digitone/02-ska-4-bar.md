# Make a 4-bar ska song

This is the same 4-bar, 140 BPM ska loop as on the Riddim and Digitakt. The Digitone has only **four synth tracks**, so the kick and snare share track 1, using a **Sound lock** for the snare.

| Track | Part | Steps in each bar (16 steps) |
|---|---|---|
| T1 | Kick, with the snare Sound-locked onto its steps | kick and snare rows of the grid below |
| T2 | Hi-hat | the grid below |
| T3 | Bass | 1, 5, 9, 13 (one note per beat) |
| T4 | Keys skank (chord) | 3, 7, 11, 15 (every "and") |

**The beat** (16 steps, one bar; see also *Drum grooves*):

```groove
ska
```

The chords are **I – IV – V – I**, one per bar.

**Plan:** program bar 1 with 16 steps, stretch the pattern to 64 steps (4 bars), then move the bass and skank to the IV and V in bars 2 and 3.

## Before you start

Select an empty pattern. See *Find a clear bank*.

## 1. Tempo

1. Press **[TEMPO]** and turn **LEVEL/DATA** to **140**. Press the knob while turning to move 4 BPM at a time.
2. Leave **SWING** at 50%. It's on knob E in the same menu.
3. Press **[NO]** to leave the menu.

## 2. Load Sounds onto the four tracks

For each track:

1. **Double-press [T1–4]** to open the SOUND BROWSER.
2. Scroll with **LEVEL/DATA**. Preview the highlighted Sound by playing the TRIG keys. **[BANK] + [TRIG 9–16]** switches Sound banks.
3. Press **[YES]** to load it.

Choose a kick for T1, a hi-hat for T2, a bass for T3, and an organ or piano-like keys Sound for T4.

> **Check:** the manual doesn't list the factory Sounds by name. Browse banks A and B, which hold the factory Sounds after a reset.

**Snare for the Sound lock.** Sound locks can only use Sounds in the project's Sound pool, so copy a snare there first:

1. Press **[FUNC] + [SONG MODE]** and select **MANAGE SOUNDS**.
2. Highlight a snare and press **[YES]**.
3. Press **[RIGHT]**, choose **COPY TO… → SOUND POOL**, and press **[YES]**.

**Skank chords need a polyphonic Sound.** On T4, the Sound's PLAY MODE must be **POLY**. It's in the SOUND SETUP menu.

## 3. Program bar 1 (grid recording)

1. Press **[T1]**, then **[RECORD]**. The RECORD key lights red: you're in GRID RECORDING mode.
2. **Kick:** tap steps 1, 5, 9 and 13.
3. **Snare via Sound lock:** hold step 5 and turn **LEVEL/DATA** to pick the snare from the Sound pool, then release. Do the same on step 13. A flashing TRIG key means it has a Sound lock.
4. **Hi-hat:** press **[T2]** and tap steps 3, 7, 11 and 15.
5. **Bass:** press **[T3]** and tap 1, 5, 9 and 13. New trigs use the **ROOT** note on the TRIG page.
6. **Skank chord:** press **[T4]** and tap 3, 7, 11 and 15. Then turn each step into a chord:
   1. Hold step 3 and press **[UP]**. A mini keyboard appears.
   2. Press **[YES]** to add a note, then **[UP]/[DOWN]** to move it **4 semitones** up.
   3. Press **[YES]** again and move that note **7 semitones** up. That makes a major chord.
   4. Release the trig.
   5. To give steps 7, 11 and 15 the same chord: hold step 3 and press **[RECORD]** to copy it. Then hold the destination step and press **[STOP]** to paste.
7. Press **[PLAY]** to hear the bar.

## 4. Stretch to 4 bars

1. Press **[FUNC] + [PAGE]** to open the SCALE menu, in **LENGTH PER PATTERN** mode.
2. Set **LENGTH** to **64**. **[PAGE]** steps through the total length.
3. Press **[NO]** to leave. The manual says lengthening a pattern copies the existing trigs onto the new pages, including the chords.

## 5. Change the chords in bars 2–4

Stay in GRID RECORDING mode. Hold **[PAGE]** and press **[TRIG 1–4]** to jump to a page, which is one bar.

1. Select **T3** (bass) and press **[TRIG PARAMETERS]**.
2. **Page 2:** hold the four bass trigs and turn the knob under **ROOT** up **5 semitones**: the IV.
3. **Page 3:** do the same, **7 semitones** up: the V.
4. Leave page 4 alone: back to the I.
5. Repeat steps 2–4 on **T4**. The manual says the extra chord notes follow the root, so the whole chord moves.

> **Check:** the manual describes ROOT as a track setting and says chord notes follow it. It doesn't show ROOT being locked on a held trig. If the pitch doesn't change, use the quick-note method on each trig instead: hold the trig, then **[UP]/[DOWN]**.

## 6. Listen and save

1. Press **[RECORD]** to leave grid mode, then **[PLAY]**.
2. **[FUNC] + [YES]** makes a quick *temporary* save. **[FUNC] + [NO]** goes back to it.
3. To save for good:
   1. Save the project once: **[SETTINGS] → PROJECT → SAVE PROJECT AS**, pick a slot, **[YES]**.
   2. Then save the pattern: **[SETTINGS] → PATTERN → SAVE TO PROJ → WHOLE PATTERN**.

## Optional: play it live instead

1. Select a track and play the TRIG keys. KEYBOARD mode is the default, so they form a one-octave keyboard.
2. Hold **[RECORD]** and press **[PLAY]** to live-record. Press **[PLAY]** twice while holding **[RECORD]** to toggle quantize.
3. **[FUNC] + [PTN]** opens the metronome. Its PREROLL setting gives you a count-in.

## Optional: follow the Octatrack's tempo

In the DIN rig the Octatrack sets the tempo, and the Digitone plays along.

```routing
digitone-follows-octatrack
```

1. Connect a splitter output (or the Octatrack's MIDI OUT) to the Digitone's **MIDI IN** with a 5-pin DIN cable.
2. On the Digitone, press **[SETTINGS]** → **MIDI CONFIG** → **PORT CONFIG**, and set **INPUT FROM** to **MIDI** (or **MIDI+USB**).
3. In **MIDI CONFIG** → **SYNC**, turn on **CLOCK RECEIVE** and **TRANSPORT RECEIVE**.
4. Press **[PLAY]** on the Octatrack. The Digitone starts with it, at the Octatrack's tempo; its own TEMPO setting no longer applies.

---

*Source: Elektron Digitone User Manual, OS 1.44. Sections 7.3, 7.5, 8.5.1, 9.1.1, 9.5.6, 10.2.2–10.2.5, 10.7, 10.8, 10.9.2, 10.9.6, 10.9.7, 11.2.1, 14.3.4, 14.5.1, 14.5.2 and 16.*
