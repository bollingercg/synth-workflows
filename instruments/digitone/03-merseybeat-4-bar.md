# Make a Merseybeat song

This builds a 4-bar loop at **140 BPM** in the early-1960s Liverpool "beat" style, as a contrast to the ska song. Ska puts the chords on the "and"s; Merseybeat drives straight through **on the beat**. The chords are **I – vi – IV – V**, one per bar: **C – Am – F – G**.

| Track | Part | Steps in each bar (16 steps) |
|---|---|---|
| T1 | Kick, with the snare Sound-locked onto its steps | kick and snare rows of the grid below |
| T2 | Hi-hat | the grid below |
| T3 | Bass | 1, 3, 5, 7, 9, 11, 13, 15 (root on every eighth) |
| T4 | Chord (POLY) | 1, 5, 9, 13 (every beat) |

**The beat** (16 steps, one bar; see also *Drum grooves*):

```groove
merseybeat
```

| Bar (page) | Chord | T3 bass ROOT | T4 chord ROOT | T4 chord shape |
|---|---|---|---|---|
| 1 | C | 0 | 0 | major: +4, +7 |
| 2 | Am | −3 | −3 | **minor: +3, +7** |
| 3 | F | −7 | +5 | major: +4, +7 |
| 4 | G | −5 | +7 | major: +4, +7 |

## Before you start

Select an empty pattern, set the tempo to **140**, load the Sounds, and copy a snare to the Sound pool, all as in *Make a 4-bar ska song*, steps 1–2. Choose a strummy keys or guitar-like Sound for T4, with PLAY MODE **POLY**.

## 1. Program bar 1

1. Press **[RECORD]** for GRID RECORDING mode.
2. **T1:** kick on 1, 5, 9, 13, then Sound-lock steps 5 and 13 to the snare, as in the ska song. For the optional snare on the "and" of 2, also tap step 7 and Sound-lock it to the snare.
3. **T2** and **T3:** tap every odd step, 1 to 15.
4. **T4:** tap 1, 5, 9 and 13. Make step 1 a major chord with the quick-note method (hold the trig, **[UP]**, **[YES]** to add notes at **+4** and **+7**), then copy it to steps 5, 9 and 13.

## 2. Stretch to 4 bars

**[FUNC] + [PAGE]** → **LENGTH 64**, as in the ska song. The chords are copied onto every page.

## 3. Change the chords in bars 2–4

1. Hold **[PAGE]** and press **[TRIG 1–4]** to jump to a page.
2. On each page, hold the **T3** trigs and set **ROOT** (on the TRIG page) to the value in the table. Do the same for **T4**.
3. **Page 2 only (Am):** for each T4 trig, hold it, press **[UP]**, and move the **+4** note **down one** to **+3**. That turns A major into **A minor**.

> **Check:** as in the ska song, the manual doesn't show ROOT being locked on held trigs. If it doesn't move, set each trig's notes with the quick-note method instead.

## 4. Listen and save

Leave grid mode, press **[PLAY]**, and save with **[SETTINGS] → PATTERN → SAVE TO PROJ**, as in the ska song.

## Optional: swing

Merseybeat is mostly played straight, but some songs have a light **shuffle**: each offbeat eighth (the "and") lands a little late, at the third note of a triplet. **SWING doesn't work here:** the Digitone's SWING (51–80%) delays every second 16th step, and every part in this song sits on odd steps. Instead, nudge the offbeat trigs late with **micro timing**:

1. In GRID RECORDING mode, select **T2** (hi-hat).
2. On each page, **hold the trigs on steps 3, 7, 11 and 15** together, and press **[RIGHT]**. The offset applies to all the held trigs.
3. Nudge them about **two-thirds of the way** toward the next step, then release.
4. Do the same for **T3** (bass), on all four pages.

> **Check:** the manual doesn't give the micro-timing units. A triplet shuffle is a sixth of a beat late, which is +16 on a 1/384-note grid. Use your ears.

---

*Source: Elektron Digitone User Manual, OS 1.44. Sections 9.5.6, 10.2.2, 10.7, 10.8 and 11.2.1.*
