# Make a 4-bar ska song

This is the same 4-bar, 140 BPM ska loop as the other instruments. The Octatrack plays **samples**, so each part is a sample on its own track, and the chords move by changing **pitch** per step.

| Track | Part | Steps in each bar (16 steps) |
|---|---|---|
| 1 | Kick | the grid below |
| 2 | Snare | the grid below |
| 3 | Hi-hat | the grid below |
| 4 | Bass (a single bass note) | 1, 5, 9, 13 |
| 5 | Skank (a single chord stab) | 3, 7, 11, 15 |

**The beat** (16 steps, one bar; see also *Drum grooves*):

```groove
ska
```

The chords are **I – IV – V – I**, one per bar.

## Before you start

1. Load an empty bank or project. See *Find a clear bank*.
2. Mount a set with samples in its audio pool. The **PRESETS** set on the CF card that ships with the Octatrack has a full audio pool.

> **Check:** the manual doesn't list the PRESETS sample folders. Look for a kick, snare, hi-hat, a bass note and an organ or piano **chord stab**.

## 1. Tempo and length

1. Press **[TEMPO]** and turn **LEVEL** to **140**. **[UP]/[DOWN]** change the decimals.
2. Press **[FUNC] + [PAGE]** to open SCALE SETUP. Leave **PATTERN SCALE** at 16 steps for now.
3. Optional metronome: **[CUE] + [TEMPO]** toggles it on and off.

## 2. A Flex machine and a sample on tracks 1–5

For each track:

1. Press **[TRACK n]**.
2. Press **[FUNC] + [SRC]** to open SRC SETUP. Press **[LEFT]** for the machine list, choose **FLEX**, and press **[YES]**.
3. Press **[RIGHT]** for the sample slot list.
4. Pick an empty slot and press **[YES]**. This opens the audio pool. Choose the sample and press **[YES]**.

## 3. Program bar 1 (grid recording)

1. Press **[RECORD]**. It lights red: you're in GRID RECORDING mode.
2. For each track, press **[TRACK n]** and tap the steps from the table.
3. Press **[PLAY]** to hear it. **[TRIG] + [YES]** previews a single step.

## 4. Stretch to 4 bars

1. Press **[FUNC] + [PAGE]** and set **PATTERN SCALE** to **64** steps. Pressing **[PAGE]** in this menu steps through the total length.
2. The manual says the trigs are copied onto the new pages automatically, unless that's turned off in PERSONALIZE.

## 5. Change the chords in bars 2–4

Stay in GRID RECORDING mode. Press **[PAGE]** to move between the four pages, one bar each.

1. Press **[TRACK 4]** (bass), then **[SRC]**.
2. **Page 2:** hold the bass trigs and turn **knob A** (**PTCH**) to **+5**: the IV.
3. **Page 3:** do the same with **+7**: the V.
4. Leave page 4 at **0**.
5. Repeat for **[TRACK 5]** (skank). Holding a trig and turning a knob sets a **parameter lock** on that step, and a flashing TRIG key shows it.

## 6. Keep it

- The Octatrack saves to the card automatically.
- To mark this version, press **[FUNC] + [PROJ]**, a quick SAVE.
- To keep this part's sounds, save the part: press **[PART]**, then **[FUNC] + [PART] → SAVE**. Then **[FUNC] + [CUE]** can reload it after tweaking.

## Optional: play it live instead

1. Press **[FUNC] + [UP]/[DOWN]** to choose the **CHROMATIC** trig mode. The TRIG keys become a two-octave keyboard, with the sample's root on **[TRIG 13]**.
2. Hold **[RECORD]** and press **[PLAY]** to live-record. Live recording is quantized to whole steps by default.
3. In the default **TRACKS** trig mode, **[TRIG 9–16]** play tracks 1–8. That works well for recording drums live.

---

*Source: Elektron Octatrack MKII User Manual, OS 1.40C. Sections 4.4, 6.1.4–6.3.2, 8.4.1, 8.6.6, 8.9, 10.2.2, 10.2.3, 12.3, 12.5, 12.7.1, 12.7.2 and 12.15.*
