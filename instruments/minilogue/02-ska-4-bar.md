# Make a 4-bar ska skank

This is the keys skank from the 4-bar, 140 BPM ska loop on the other instruments: a major chord on every "and", following **I – IV – V – I** (C, F, G, C), one chord per bar.

**The limit:** the minilogue's sequencer has **16 steps**. A skank needs eight 1/8-note slots per bar, so 16 steps hold only **2 bars**. The plan is to record **one bar** of skank in C and play the four bars by **transposing it from the keyboard** while it runs.

## Before you start

Start from an initialized Program in a user slot. See *Init a program*.

## 1. Shape a short, choppy sound

Starting from the init sound:

1. **Voice mode:** press **[5]** (CHORD), then turn **VOICE MODE DEPTH** until the display shows **Maj**. Now one key plays a whole major chord.
2. **AMP EG:** ATTACK at 0, DECAY about a quarter, SUSTAIN at 0, RELEASE low. The chord stabs and stops.
3. **FILTER:** CUTOFF about halfway, RESONANCE low. Turn CUTOFF until the stab sounds like an organ or a muted guitar.
4. **VCO 1 and VCO 2:** a square or saw wave on both sounds fullest. Detune VCO 2 slightly with its PITCH knob.

## 2. Set tempo and step length

1. Press **[EDIT MODE]** until the display shows **SEQ EDIT**.
2. Press **[1]** (BPM) and turn **PROGRAM/VALUE** to **140.0**.
3. Press **[2]** (SEQ PARAMETER). Each press of **[2]** moves to the next page:
   - **Step Length:** **8** (one bar).
   - **Step Resolution:** **1/8**.
   - **Default Gate Time:** about **40%**, so each stab stays short.
4. Press **[EXIT]**.

## 3. Step-record one bar

The bar is: rest, chord, rest, chord, rest, chord, rest, chord.

1. With the sequencer stopped, press **[REC]**. The display shows **STEP REC** and **STEP 1**.
2. Press **[REST]** for step 1.
3. Press and release **C** for step 2. Check the display shows C before you let go. The step moves on when you release.
4. Repeat: **[REST]**, **C**, **[REST]**, **C**, **[REST]**, **C**.
5. Recording stops by itself after step 8.
6. Press **[PLAY]** to hear one bar of skank in C. Press **[PLAY]** again to stop.

## 4. Play the four bars with key trigger

Key trigger lets the keyboard start the sequence and **transpose** it: a different key plays the whole bar from that note.

1. Hold **[PLAY]** and press **[SHIFT]**. **SHIFT** and **PLAY** both blink: key trigger **hold** is on, so the sequence keeps going after you let go.
2. Press **C** on the downbeat. Then press **F** at the start of bar 2, **G** at the start of bar 3 and **C** at bar 4.
3. Press **[SHIFT]** to cancel the hold, then **[SHIFT] + [PLAY]** to turn key trigger off.

> **Check:** the manual says pressing the sequence's first recorded note plays it as recorded. Here step 1 is a rest and step 2 is C. If C plays the bar at the wrong pitch, try the key a semitone or octave away and note which one is "home".

## 5. Save it

1. Press **[WRITE]**. The display asks **Where to write?**
2. Turn **PROGRAM/VALUE** to your user slot (101–200), and press **[WRITE]**. The display shows **Complete**. The sound, tempo and sequence are all saved in the Program.

## Optional: all 4 bars in the sequencer

This stores the whole loop with no playing, but the skank moves to **beats 2 and 4**, a slower, rocksteady feel:

1. In **SEQ EDIT → [2]**, set **Step Length 16** and **Step Resolution 1/4**. Now 16 steps = 4 bars.
2. Step-record: **REST, C, REST, C · REST, F, REST, F · REST, G, REST, G · REST, C, REST, C**.

---

*Source: Korg minilogue Owner's Manual (E5). "Playing the Sequencer", "Voice modes", "Sequencer" (step recording) and "SEQ EDIT mode".*
