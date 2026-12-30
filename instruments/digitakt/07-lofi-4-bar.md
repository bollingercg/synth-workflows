# Make a lo-fi hip-hop song

**Lo-fi hip-hop** is slow, dusty and soft: a lazy boom-bap drum beat, jazzy **seventh chords**, and sound that seems to come off an old tape. This loop runs at **80 BPM**. The chords are **ii – V – I – vi**, one per bar: **Dm7 – G7 – Cmaj7 – Am7**.

The **bass plays each chord's root**, so the chord part leaves it out and plays only the third, fifth and seventh. That keeps each chord to three notes, and each one is a small move from the last.

| Track | Part | Steps in each bar (16 steps) |
|---|---|---|
| 1 | Kick | the grid below |
| 2 | Snare | the grid below |
| 3 | Hi-hat | the grid below |
| 4 | Bass | 1, 8, 11 (with the kick) |
| 5, 6, 7 | Chord: low, middle, high note | 1, 11 |
| 8 | Vinyl crackle (optional) | 1 |

**The beat** (16 steps, one bar; see also *Drum grooves*):

```groove
lofi
```

**NOTE** values for each bar, in semitones (set as parameter locks):

| Bar (page) | Chord | T4 bass | T5 low | T6 middle | T7 high |
|---|---|---|---|---|---|
| 1 | Dm7 | +2 (D) | −7 (F) | −3 (A) | 0 (C) |
| 2 | G7 | −5 (G) | −7 (F) | −1 (B) | +2 (D) |
| 3 | Cmaj7 | 0 (C) | −8 (E) | −5 (G) | −1 (B) |
| 4 | Am7 | −3 (A) | −8 (E) | −5 (G) | 0 (C) |

## Before you start

Select an empty pattern (see *Find a clear bank*), and set the tempo to **80** as in *Make a 4-bar ska song*.

## 1. Load the samples

Load samples as in the ska song, step 2:

- **T1–T3:** a soft, thumpy kick, a loose snare and a dull hi-hat.
- **T4:** a round bass note in C.
- **T5, T6, T7:** the **same** single electric piano note in C on all three. Pick a single note, not a chord.
- **T8:** a vinyl crackle or room noise, if you have one. The song works without it.

## 2. Program bar 1

1. Press **[RECORD]** for GRID RECORDING mode, and tap the steps from the first table on each track.
2. On **T3**, raise **VEL** on the accented hats (TRIG page), or lower it on the others.
3. On **T5–T7**, hold the trig on step 1 and set its note **LEN** (TRIG page) to **1/2**, so the first chord rings.
4. **Page 1 locks:** on each of tracks 4–7, hold the trigs and set **NOTE** from bar 1 of the second table.

## 3. Stretch and change chords

1. **[FUNC] + [PAGE]** → **LENGTH 64**. The trigs and their locks are copied onto pages 2–4.
2. On pages 2–4, hold the trigs of tracks 4–7 and set **NOTE** from the table, as in *Make a Merseybeat song*, step 4.
3. If the crackle sample lasts 12 seconds or more (the whole loop), keep only its first trig, on page 1.

## 4. Swing it

Press **[TEMPO]** and turn **SWING** (knob E) up to about **58%**. SWING delays every second 16th step, so here it moves **step 8** (kick, hat and bass) and **step 16** (hat). Those late notes give the beat its lazy limp.

## 5. Make it dusty

1. **Dull the top:** on T5–T7, turn the filter **FREQ** down until the piano sounds like it's in the next room. Do a little of the same on T3.
2. **Crush it:** on the SRC page, turn up the bit reduction (**BR**) slightly on the drums.
3. **Space:** on T5–T7, add a little **REV** send on the AMP page.

> **Check:** BR's place on the SRC page wasn't confirmed in the manual. Too much of it sounds like a broken radio, so stop as soon as you notice it.

## 6. Listen and save

Leave grid mode, press **[PLAY]**, and save as in the ska song (**[FUNC] + [SETTINGS]** for SAVE PROJECT AS).

## Optional: play the bass on the triode

In the current rig the Digitakt can play the MeeBlip triode instead of the bass sample.

```routing
triode-through-the-digitakt
```

1. Select a **MIDI track** (**[TRK]** plus one of **[TRIG 9–16]**) and set **CHAN** on its SRC page to the triode's channel.
2. Put trigs on steps **1, 8 and 11** of each page. Set their notes to **D, low G, C and low A**, one per page.
3. Mute T4. On the triode, turn **CUTOFF** low and **SUB OSC** on for a soft, deep bass.

> **Check:** the triode's channel in this rig isn't recorded. See *Connect and play* on the triode, step 2, to set it.

---

*Source: Elektron Digitakt User Manual, OS 1.54. Sections 10.2.2, 10.7, 10.8, 10.9.5 and 11.2. The groove and chords were written for this app.*
