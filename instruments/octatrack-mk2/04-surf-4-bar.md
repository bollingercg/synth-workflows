# Make a 4-bar surf song

Surf is early-1960s instrumental rock: trebly guitar drenched in **spring reverb**, fast **tremolo picking** (the same chord repeated as quick as possible) and a driving beat. Its drum beat is the **Merseybeat** groove, played brisk: this loop runs at **160 BPM**.

The chords walk down **Am – G – F – E**, one per bar. The last chord is E **major** (with G♯), which pulls hard back to Am. Every voice steps down together, so the chords slide like a guitar moving down the neck.

| Bar | Chord | Notes | Semitones from C |
|---|---|---|---|
| 1 | Am | A, C, E | −3, 0, +4 |
| 2 | G | G, B, D | −5, −1, +2 |
| 3 | F | F, A, C | −7, −3, 0 |
| 4 | E | E, G♯, B | −8, −4, −1 |

The Octatrack has a real **spring reverb** effect, the sound at the heart of surf.

| Track | Part | Steps in each bar |
|---|---|---|
| 1–3 | Kick, snare, hi-hat | the Merseybeat groove below, **with** step 7 |
| 4 | Bass | 1, 3, 5, 7, 9, 11, 13, 15 (root on every eighth) |
| 5, 6, 7 | Chord: low, middle, high note | 1, 5, 9, 13, pulsed by an LFO for the tremolo |

```groove
merseybeat
```

**PTCH** values for each bar, in semitones:

| Bar (page) | Chord | T4 bass | T5 low | T6 middle | T7 high |
|---|---|---|---|---|---|
| 1 | Am | −3 | −3 (A) | 0 (C) | +4 (E) |
| 2 | G | −5 | −5 (G) | −1 (B) | +2 (D) |
| 3 | F | −7 | −7 (F) | −3 (A) | 0 (C) |
| 4 | E | −8 | −8 (E) | −4 (G♯) | −1 (B) |

## Before you start

Set up tracks 1–7 exactly as in *Make a Merseybeat song*, with the tempo at **160**. Use a sustained single-note sample on T5–T7, so the LFO has something to chop.

## 1. Program the pattern

1. In GRID RECORDING mode, tap the steps from the first table.
2. Lock **PTCH** on page 1, stretch with **[FUNC] + [PAGE]** → **PATTERN SCALE 64**, then lock pages 2–4 from the second table, as in *Make a Merseybeat song*, steps 1–3.

## 2. Tremolo with an LFO

Do this on **T5**, then T6 and T7:

1. Press **[TRACK 5]**, then **[FUNC] + [LFO]** to open LFO SETUP.
2. On LFO1: **PMTR** → the AMP page's **VOL**, **WAVE** → square, **TRIG** → **TRIG** (restarts on each chord).
3. Back on the LFO page (**[LFO]**), set **DEP1** high, then raise **SPD1** (and **MULT** in the setup page) until you hear **four pulses per beat**.

> **Check:** the manual says only that SPD values of 16, 32 or 64 lock to straight beats, and that MULT multiplies SPD. Find the 16th-note speed by ear, then copy the same settings to T6 and T7.

## 3. Spring reverb

1. On T5, open the **FX2** setup (**[FUNC] + [FX2]**) and choose **SPRING REVERB**.
2. On the **FX2** page: **TIME** long, **MIX** about halfway. In the setup page, **TYPE** at its most "springy" setting.
3. Repeat on T6 and T7.

> **Check:** the manual lists Spring Reverb as an FX2 effect but this workflow's way of choosing it, **[FUNC] + [FX2]**, isn't confirmed. If it doesn't open a list, see the manual's section 11.4.10.

## Optional: the Wipeout break

In a second pattern, put a low tom sample on T3 with a trig on every step for 2 bars, accented as in *Drum grooves → Surf tom pattern* (lock a higher **VOL** on the accents). Chain the two patterns.

---

*Source: Elektron Octatrack MKII User Manual, OS 1.40C. Sections 11.4.7–11.4.10, B.14. Groove: The Drummer's Bible, 2nd ed., pp. 164–166.*
