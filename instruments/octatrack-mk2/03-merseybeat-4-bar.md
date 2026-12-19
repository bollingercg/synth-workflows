# Make a Merseybeat song

This builds a 4-bar loop at **140 BPM** in the early-1960s Liverpool "beat" style, as a contrast to the ska song. Ska puts the chords on the "and"s; Merseybeat drives straight through **on the beat**. The chords are **I – vi – IV – V**, one per bar: **C – Am – F – G**.

**Why three chord tracks:** pitching a C-major chord sample down 3 semitones gives **A major**, not A minor. So the chord is built from **three tracks** playing the same single-note sample at different pitches.

| Track | Part | Steps in each bar (16 steps) |
|---|---|---|
| 1 | Kick | 1, 9 |
| 2 | Snare | 5, 13 |
| 3 | Hi-hat | 1, 3, 5, 7, 9, 11, 13, 15 (every eighth) |
| 4 | Bass | 1, 3, 5, 7, 9, 11, 13, 15 (root on every eighth) |
| 5, 6, 7 | Chord: low, middle, high note | 1, 5, 9, 13 (every beat) |

**PTCH** (knob A on the SRC page) for each bar, in semitones. The manual gives PTCH a range of one octave up or down.

| Bar (page) | Chord | T4 bass | T5 low | T6 middle | T7 high |
|---|---|---|---|---|---|
| 1 | C | 0 | 0 (C) | +4 (E) | +7 (G) |
| 2 | Am | −3 | −3 (A) | 0 (C) | +4 (E) |
| 3 | F | −7 | 0 (C) | +5 (F) | +9 (A) |
| 4 | G | −5 | −1 (B) | +2 (D) | +7 (G) |

## Before you start

Load an empty bank or project and set the tempo to **140**, as in *Make a 4-bar ska song*. Put a **Flex** machine on tracks 1–7 (ska song, step 2):

- **T1–T3:** kick, snare, hi-hat.
- **T4:** a bass note in C.
- **T5, T6, T7:** the **same** single-note organ or piano sample in C, sustained rather than a stab.

## 1. Program bar 1

1. Press **[RECORD]** for GRID RECORDING mode, and tap the steps from the first table on each track.
2. **Page 1 locks:** press **[TRACK 6]**, then **[SRC]**, hold its four trigs and turn **PTCH** to **+4**. Do the same on **[TRACK 7]** with **+7**.

## 2. Stretch to 4 bars

**[FUNC] + [PAGE]** → **PATTERN SCALE 64**, as in the ska song. The trigs and their locks are copied onto pages 2–4.

## 3. Change the chords in bars 2–4

Press **[PAGE]** to move between pages. On each page, for tracks 4–7: press **[TRACK n]**, then **[SRC]**, hold all that track's trigs on the page, and turn **PTCH** to the value in the second table.

## 4. Keep it

Press **[FUNC] + [PROJ]** for a quick SAVE, and save the part, as in the ska song.

---

*Source: Elektron Octatrack MKII User Manual, OS 1.40C. Sections 8.6.6, 10.2.2, 12.3 and 12.7 (Flex machine PTCH range).*
