# Make a Merseybeat bassline

This is the bass of a 4-bar, 140 BPM **Merseybeat** loop: the early-1960s Liverpool "beat" sound. The chords are **I – vi – IV – V** (C – Am – F – G), and the bass bounces **root, fifth, octave, fifth** on each beat.

| Bar | Chord | Steps | Notes |
|---|---|---|---|
| 1 | C | 1–4 | C, G, high C, G |
| 2 | Am | 5–8 | A, E, high A, E |
| 3 | F | 9–12 | F, C, high F, C |
| 4 | G | 13–16 | G, D, high G, D |

The roots step down C → A → F, then up to G, so start bar 2's A *below* the first C, and bar 3's F below that. G sits just above F.

## Before you start

Start from an initialized Program in a user slot, with a round bass sound. See *Init a program* and *Make a 4-bar ska bassline*, step 1.

## 1. Set tempo and step length

In **SEQ EDIT** (see *Make a 4-bar ska bassline*, step 2):

- **BPM:** **140.0**
- **Step Length:** **16**
- **Step Resolution:** **1/4**
- **Default Gate Time:** about **50%**, for a bouncy bass.

## 2. Step-record the bassline

1. With the sequencer stopped, press **[REC]**.
2. Play the 16 notes from the table in order, releasing each key to move on.
3. Press **[PLAY]** to hear the four bars.

The monologue's keyboard is 25 keys. If the low F runs off the bottom, move the **OCTAVE** switch down one before step 9, and back up for the G.

## 3. Save it

Press **[WRITE]**, choose your user slot (81–100), and press **[WRITE]** again.

## Optional: swing

This bassline has **no offbeats to swing**: every note lands on a beat. The monologue's **Swing** (SEQ EDIT → SEQ PARAMETER, −75% to +75%) shifts every other step, which at 1/4 means **beats 2 and 4**. That sounds lopsided, not shuffled.

**For a shuffle:**
- leave Swing at **0%** and let the drum machine's shuffled hi-hat carry it; or
- play the bass from the **KeyStep 32** instead, using its shuffled eighth-note version (see *Sequence the Merseybeat bass*). Sixteen steps at 1/8 would only hold 2 bars here.

> **Check:** the manual says only that Swing "adjusts the intensity of the swing", not which steps move.

---

*Source: Korg monologue Owner's Manual (E3). "Sequencer" (step recording) and "SEQ EDIT mode".*
