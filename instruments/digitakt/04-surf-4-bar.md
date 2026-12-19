# Make a 4-bar surf song

Surf is early-1960s instrumental rock: trebly guitar drenched in **spring reverb**, fast **tremolo picking** (the same chord repeated as quick as possible) and a driving beat. Its drum beat is the **Merseybeat** groove, played brisk: this loop runs at **160 BPM**.

The chords walk down **Am – G – F – E**, one per bar. The last chord is E **major** (with G♯), which pulls hard back to Am. Every voice steps down together, so the chords slide like a guitar moving down the neck.

| Bar | Chord | Notes | Semitones from C |
|---|---|---|---|
| 1 | Am | A, C, E | −3, 0, +4 |
| 2 | G | G, B, D | −5, −1, +2 |
| 3 | F | F, A, C | −7, −3, 0 |
| 4 | E | E, G♯, B | −8, −4, −1 |

| Track | Part | Steps in each bar |
|---|---|---|
| 1–3 | Kick, snare, hi-hat | the Merseybeat groove below, **with** step 7 |
| 4 | Bass | 1, 3, 5, 7, 9, 11, 13, 15 (root on every eighth) |
| 5, 6, 7 | Chord: low, middle, high note | 1, 5, 9, 13, each **retriggered** at 1/16 for the tremolo |

```groove
merseybeat
```

**NOTE** values for each bar (parameter locks), in semitones:

| Bar (page) | Chord | T4 bass | T5 low | T6 middle | T7 high |
|---|---|---|---|---|---|
| 1 | Am | −3 | −3 (A) | 0 (C) | +4 (E) |
| 2 | G | −5 | −5 (G) | −1 (B) | +2 (D) |
| 3 | F | −7 | −7 (F) | −3 (A) | 0 (C) |
| 4 | E | −8 | −8 (E) | −4 (G♯) | −1 (B) |

## Before you start

Select an empty pattern and set the tempo to **160**. Load samples as in *Make a Merseybeat song*: drums on T1–T3, a bass note in C on T4, and the **same** single-note sample in C on T5–T7. A clean electric-guitar or bright organ note suits surf.

## 1. Program bar 1

1. Press **[RECORD]** for GRID RECORDING mode, and tap the steps from the first table.
2. **Tremolo:** select **T5**, hold its four trigs (1, 5, 9, 13) and press **[UP]**. In the Retrig menu, turn **RETRIG** on (knob A) and set **RATE** to **1/16**. Release. Do the same on **T6** and **T7**.
3. **Page 1 locks:** hold each track's trigs and set **NOTE** from the second table: T4 −3, T5 −3, T6 0, T7 +4.

## 2. Stretch and change chords

1. **[FUNC] + [PAGE]** → **LENGTH 64**. Trigs, retrigs and locks are copied onto pages 2–4.
2. On pages 2–4, hold the trigs of tracks 4–7 and set **NOTE** from the table, as in *Make a Merseybeat song*, step 4.

> **Check:** the manual doesn't say how long a retrig keeps going. If the tremolo stops after one 16th, set each chord trig's note **LEN** (TRIG page) to **1/4**, so it lasts the whole beat.

## 3. Spring it

On **T5–T7** (and a little on T4), turn up the **REV** send on the **AMP** page. Press **[FUNC] + [AMP]** to shape the reverb itself: long decay, not too dark.

## Optional: the Wipeout break

Program *Drum grooves → Surf tom pattern* in a second pattern: a low tom on every step for 2 bars (LENGTH 32), with the accented steps at a higher velocity. Chain the two patterns.

---

*Source: Elektron Digitakt User Manual, OS 1.54. Sections 10.4, 10.8, 11.6.6 and 13.3. Groove: The Drummer's Bible, 2nd ed., pp. 164–166.*
