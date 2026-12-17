# Make a 4-bar ska skank with the arpeggiator

The microKORG has no sequencer, but its **arpeggiator** can play the skank for you. Set to **Trigger**, it plays the *whole chord you hold* on every step. Then switch off the on-beat steps and only the "and"s are left.

This is the keys skank from the 4-bar, 140 BPM ska loop on the other instruments: **I – IV – V – I** (C, F, G, C), one chord per bar. You change chords by hand. The arpeggiator keeps the rhythm.

| Step | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Count | 1 | and | 2 | and | 3 | and | 4 | and |
| Plays? | off | **chord** | off | **chord** | off | **chord** | off | **chord** |

## Before you start

Start from an initialized program. See *Init a program*.

## 1. Shape a short, choppy sound

The knobs control whichever section the **EDIT SELECT 1** dial points to.

1. **AMP EG:** set ATTACK 0, DECAY short, SUSTAIN 0 and RELEASE short. Each chord stabs and stops.
2. **FILTER:** set CUTOFF about halfway and RESONANCE low. Adjust CUTOFF until the stab sounds like an organ or a muted guitar.

> **Check:** the microKORG plays 4 notes at once. A 3-note chord fits, but only if **VOICE → ASSIGN** is **Poly**. If only one note sounds, change it.

## 2. Set up the arpeggiator

1. Press **[ARPEGGIATOR ON/OFF]**. The key lights.
2. Turn the **EDIT SELECT 2** dial to **ARPEG.A**:
   - knob **1** TEMPO: **140**
   - knob **2** RESOLUTION: **1/8**
   - knob **3** GATE: about **30**, for short stabs
   - knob **4** TYPE: **Trigger**
3. Turn **EDIT SELECT 2** to **ARPEG.B**:
   - knob **1** LATCH: **ON**, so the chord keeps going after you let go
   - knob **3** KEY SYNC: **ON**, so the pattern restarts at step 1 when you play
   - knob **4** LAST STEP: **8**

## 3. Mute the on-beats

With **EDIT SELECT 2** on ARPEG.A or ARPEG.B, the **PROGRAM NUMBER** keys become **step keys**. A lit key plays; a blinking key is a rest.

1. Press **[1]**, **[3]**, **[5]** and **[7]** so they blink.
2. Leave **[2]**, **[4]**, **[6]** and **[8]** lit.

> **Check:** the manual's wording says keys 1–5 act as step keys, but LAST STEP goes up to 8. If keys 6–8 don't respond, set LAST STEP to 4 and mute only steps 1 and 3. That pattern repeats twice per bar.

## 4. Play the four bars

1. Hold a **C major** chord (C, E, G) and let go. Latch keeps it skanking.
2. At each new bar, play the next chord: **F major** (F, A, C), then **G major** (G, B, D), then back to **C**.
3. To stop, press **[ARPEGGIATOR ON/OFF]**.

## 5. Save it

The arpeggiator settings, step on/off pattern included, are saved with the program.

1. Press **[WRITE]**. The program number blinks.
2. Select your slot, then press **[WRITE]** again.

## Optional: lock to the Digitakt or other gear

If MIDI CLOCK is External (or Auto with clock coming in), the arpeggiator follows the external tempo and ignores its own TEMPO setting. Then the skank stays in time with the rest of the band.

---

*Source: Korg microKORG Owner's Manual (E2). "Using the arpeggiator" (p. 11), "ARPEG. A" (p. 44), "ARPEG. B" (p. 45) and "Saving a program" (p. 58).*
