# Make a Merseybeat song

This builds a 4-bar loop at **140 BPM** in the early-1960s Liverpool "beat" style, as a contrast to the ska song. Ska puts the chords on the "and"s; Merseybeat drives straight through **on the beat**.

The chords are **I – vi – IV – V**, one per bar: **C – Am – F – G**.

**Why three chord tracks:** each Digitakt audio track plays one sample at a time, and pitching a C-major chord sample down 3 semitones gives **A major**, not A minor. So the chord is built from **three tracks**, each playing one note of the same organ or piano sample.

| Track | Part | Steps in each bar (16 steps) |
|---|---|---|
| 1 | Kick | 1, 9 (beats 1 and 3) |
| 2 | Snare | 5, 13 (beats 2 and 4) |
| 3 | Hi-hat | 1, 3, 5, 7, 9, 11, 13, 15 (every eighth) |
| 4 | Bass | 1, 3, 5, 7, 9, 11, 13, 15 (root on every eighth) |
| 5, 6, 7 | Chord: low, middle, high note | 1, 5, 9, 13 (every beat) |

**NOTE** values for each bar, in semitones (set as parameter locks):

| Bar (page) | Chord | T4 bass | T5 low | T6 middle | T7 high |
|---|---|---|---|---|---|
| 1 | C | 0 | 0 (C) | +4 (E) | +7 (G) |
| 2 | Am | −3 | −3 (A) | 0 (C) | +4 (E) |
| 3 | F | −7 | 0 (C) | +5 (F) | +9 (A) |
| 4 | G | −5 | −1 (B) | +2 (D) | +7 (G) |

## Before you start

Select an empty pattern (see *Find a clear bank*), and set the tempo to **140** as in *Make a 4-bar ska song*.

## 1. Load the samples

Load samples as in the ska song, step 2:

- **T1–T3:** kick, snare, hi-hat.
- **T4:** a bass note in C.
- **T5, T6, T7:** the **same** single-note organ or piano sample in C on all three. Pick a sustained sound, not a chord.

## 2. Program bar 1

1. Press **[RECORD]** for GRID RECORDING mode, and tap the steps from the first table on each track.
2. **Page 1 locks:** select **T6**, press **[TRIG PARAMETERS]**, hold its four trigs and turn **NOTE** to **+4**. Do the same on **T7** with **+7**.
3. Press **[PLAY]**: a C-major chord on every beat over the beat.

## 3. Stretch to 4 bars

**[FUNC] + [PAGE]** → **LENGTH 64**, as in the ska song. The trigs and their locks are copied onto pages 2–4.

## 4. Change the chords in bars 2–4

Still in GRID RECORDING mode, press **[PAGE]** to move between pages. On each page, for each of tracks 4–7: select the track, hold all its trigs on that page, and turn **NOTE** to the value from the second table.

## 5. Listen and save

Leave grid mode, press **[PLAY]**, and save as in the ska song (**[FUNC] + [SETTINGS]** for SAVE PROJECT AS).

**About shuffle:** the Digitakt's **SWING** (on **[TEMPO]**, knob E, 51–80%) delays every second 16th step. These parts all sit on odd steps, so swing won't change them. Merseybeat is usually played straight anyway.

---

*Source: Elektron Digitakt User Manual, OS 1.54. Sections 10.2.2, 10.7, 10.8, 10.9.5 and 11.2.*
