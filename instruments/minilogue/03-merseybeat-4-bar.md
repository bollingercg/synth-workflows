# Make a Merseybeat strum

This is the strummed keys part of a 4-bar, 140 BPM **Merseybeat** loop: the early-1960s Liverpool "beat" sound. Where the ska skank hits the "and"s, this plays a full chord **on every beat**, following **I – vi – IV – V** (C – Am – F – G).

**Good news:** one chord per beat for 4 bars is exactly **16 steps** at **1/4**, so the whole part fits in the sequencer. No key-trigger trick this time.

| Bar | Chord | Steps | Keys to hold together |
|---|---|---|---|
| 1 | C | 1–4 | C, E, G |
| 2 | Am | 5–8 | A (below C), C, E |
| 3 | F | 9–12 | C, F, A |
| 4 | G | 13–16 | B (below C), D, G |

## Before you start

Start from an initialized Program in a user slot. See *Init a program*.

## 1. Shape a strummy sound

1. **Voice mode:** press **[1]** (POLY). CHORD mode can't be used here: it plays one chord type for every key, and this loop needs a minor chord (Am) as well as majors.
2. **AMP EG:** ATTACK at 0, DECAY about halfway, SUSTAIN about a quarter, RELEASE short. Each chord rings, then fades.
3. **FILTER:** CUTOFF a little past halfway, so it's bright like a guitar.

## 2. Set tempo and step length

In **SEQ EDIT** (see *Make a 4-bar ska skank*, step 2):

- **BPM:** **140.0**
- **Step Length:** **16**
- **Step Resolution:** **1/4**
- **Default Gate Time:** about **75%**, so the chords ring most of the beat.

## 3. Step-record the chords

1. With the sequencer stopped, press **[REC]**.
2. For each step, press the **three keys** of that bar's chord together, check the display, then release all three. The step moves on.
3. Play C four times, Am four times, F four times, G four times. Recording stops after step 16.
4. Press **[PLAY]** to hear it.

The minilogue has 4 voices, so three-note chords fit with one to spare.

## 4. Save it

Press **[WRITE]**, choose your user slot (101–200), and press **[WRITE]** again.

## Optional: swing

This part has **no offbeats to swing**: every chord lands on a beat. The minilogue's **Swing** (SEQ EDIT → SEQ PARAMETER, −75% to +75%) shifts every other step, which at 1/4 means **beats 2 and 4**. That sounds lopsided, not shuffled.

**For a shuffle:** leave Swing at **0%** and let the drums carry it. Shuffle the drum machine's hi-hat (see its *Make a Merseybeat song*), and these straight chords on the beat will sit inside the groove.

> **Check:** the manual says only that Swing "adjusts the intensity of the swing", not which steps move. Try +25% to hear it for yourself.

---

*Source: Korg minilogue Owner's Manual (E5). "Voice modes", "Sequencer" (step recording) and "SEQ EDIT mode".*
