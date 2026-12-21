# Make a 4-bar ska song

This workflow builds a 4-bar loop at **140 BPM** from the three core ska parts, the same as on the Riddim, so the two devices can be compared:

| Track | Part | Steps in each bar (16 steps) |
|---|---|---|
| 1 | Kick | the grid below |
| 2 | Snare | the grid below |
| 3 | Hi-hat | the grid below |
| 4 | Bass | 1, 5, 9, 13 (one note per beat) |
| 5 | Keys skank | 3, 7, 11, 15 (every "and") |

**The beat** (16 steps, one bar; see also *Drum grooves*):

```groove
ska
```

Each Digitakt step is a 16th note, so beat 1 is step 1 and the **&** of 1 is step 3.

The chords are **I – IV – V – I**, one per bar.

**Plan:** program bar 1 with 16 steps, stretch the pattern to 64 steps (4 bars), then change the bass and keys notes in bars 2–4.

## Before you start

Select an empty pattern. See *Find a clear bank*.

## 1. Tempo

1. Press **[TEMPO]** and turn **LEVEL/DATA** to **140**. Press the knob while turning to move 8 BPM at a time.
2. Leave **SWING** at 50% (straight). It's on knob E in the same menu if you want some shuffle later.
3. Press **[NO]** to leave the menu.

## 2. Load the samples

Do this once for each of tracks 1–5:

1. Press **[TRK] + [TRIG n]** to select track *n*.
2. Press **[SRC]** and turn **knob D** to open the sample list.
3. A new project's list is empty. Press **[FUNC] + [YES]** to open the SAMPLES menu, then open the **FACTORY** folder:
   - **Drums:** kick, snare and hi-hat.
   - **Synths:** a bass, and a short organ, piano or chord stab for the skank.
4. Highlight a sample and press **[FUNC] + [YES]** to preview it. Press **[YES]** to load it onto the track and into the project.

## 3. Program bar 1 (grid recording)

1. Press **[RECORD]**. It lights red: you're in GRID RECORDING mode.
2. For each track, press **[TRK] + [TRIG n]**, then tap the steps from the table above.
3. Press **[PLAY]** to hear the bar. Tapping a lit step quickly removes it.
4. Leave GRID RECORDING mode on for steps 5 and 6.

## 4. Stretch to 4 bars

1. Press **[FUNC] + [PAGE]** to open the SCALE menu. Make sure it's in **PER PATTERN** mode; **[FUNC] + [YES]** switches modes.
2. Set **LENGTH** to **64** (four pages of 16). You can also press **[PAGE]** to step the total length.
3. Press **[NO]** to leave. The manual says that when you lengthen a pattern, the existing trigs are copied onto the new pages. You now have four identical bars.

## 5. Change the chords in bars 2–4

In GRID RECORDING mode, press **[PAGE]** to move between the four 16-step pages. The PATTERN PAGE LEDs show which page you're on.

1. Select track 4 (bass) and press **[TRIG PARAMETERS]**.
2. **Page 2 (bar 2):** hold the bass trigs and turn the knob under **NOTE** to **+5** (the IV).
3. **Page 3 (bar 3):** do the same with **+7** (the V).
4. Leave page 4 at **0** (back to the I).
5. Repeat steps 2–4 for track 5, the skank.

Holding a trig and turning a knob sets a **parameter lock**, a value just for that step.

## 6. Listen and save

1. Press **[RECORD]** to leave grid mode, then **[PLAY]**.
2. Press **[FUNC] + [YES]** for a quick *temporary* save of the pattern. **[FUNC] + [NO]** reloads it if you make a mess later.
3. To save for good, press **[FUNC] + [SETTINGS]** (SAVE PROJECT AS), choose a slot, and press **[YES]**.

## Optional: play it live instead

1. Select a track, then press **[FUNC] + [TRK]** for **CHROMATIC** mode. The TRIG keys become a one-octave keyboard.
2. Hold **[RECORD]** and press **[PLAY]** to live-record. Press **[PLAY]** twice while holding **[RECORD]** to toggle automatic quantize.
3. **[FUNC] + [PTN]** opens the metronome, including the PREROLL count-in.

## Optional: follow the Octatrack's tempo

In the DIN rig the Octatrack sets the tempo, and the Digitakt plays along.

```routing
digitakt-follows-octatrack
```

1. Connect a splitter output (or the Octatrack's MIDI OUT) to the Digitakt's **MIDI IN** with a 5-pin DIN cable.
2. On the Digitakt, press **[SETTINGS]** → **MIDI CONFIG** → **PORT CONFIG**, and set **INPUT FROM** to **MIDI** (or **MIDI+USB**).
3. In **MIDI CONFIG** → **SYNC**, turn on **CLOCK RECEIVE** and **TRANSPORT RECEIVE**.
4. Press **[PLAY]** on the Octatrack. The Digitakt starts with it, at the Octatrack's tempo; its own TEMPO setting no longer applies.

---

*Source: Elektron Digitakt User Manual, OS 1.54. Sections 7.1.1, 7.1.3, 8.5.1, 9.7.1, 10.2.2, 10.2.3, 10.7, 10.8, 10.9.5, 10.9.7, 11.2, 15.1.2, 15.5.1 and 15.5.2.*
