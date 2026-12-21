# Make a 4-bar ska bassline

The monologue is **monophonic** (one note at a time), so it plays the **walking bass** from the 4-bar, 140 BPM ska loop on the other instruments: one note per beat, following **I – IV – V – I** (C, F, G, C).

Four notes per bar for four bars is exactly **16 steps**, so the whole bassline fits in the sequencer at **1/4** resolution.

| Bar | Chord | Steps | Notes |
|---|---|---|---|
| 1 | C (I) | 1–4 | C, E, G, A |
| 2 | F (IV) | 5–8 | F, A, C, D |
| 3 | G (V) | 9–12 | G, B, D, B |
| 4 | C (I) | 13–16 | C, G, E, C |

Each bar starts on the chord's root and walks up through its notes.

## Before you start

Start from an initialized Program in a user slot. See *Init a program*.

## 1. Shape a round bass sound

Starting from the init sound:

1. **VCO 1:** square wave. **VCO 2:** off or low with the MIXER, or a saw one octave up for bite.
2. **OCTAVE switch** (left of the keyboard): one step down, so C sits low.
3. **FILTER:** CUTOFF about a third, RESONANCE low.
4. **EG:** TYPE set to **A/D**, ATTACK at 0, DECAY about halfway. Each note plucks and fades.
5. **DRIVE:** a little, for warmth.

## 2. Set tempo and step length

1. Press **[EDIT MODE]** until the display shows **SEQ EDIT**.
2. Press **[5]** (BPM) and turn **PROGRAM/VALUE** to **140.0**.
3. Press **[6]** (SEQ PARAMETER). Each press of **[6]** moves to the next page:
   - **Step Length:** **16**.
   - **Step Resolution:** **1/4**.
   - **Default Gate Time:** about **60%**, so notes bounce rather than blur together.
4. Press **[EXIT]**.

## 3. Step-record the bassline

1. With the sequencer stopped, press **[REC]**. The display shows **STEP REC** and **STEP 1**.
2. Play the 16 notes from the table in order. Check the note name on the display, then release the key. The step moves on when you release.
   - Wrong note? Keep holding it and press the right key, then release.
3. Recording stops by itself after step 16.
4. Press **[PLAY]** to hear the four bars. Press **[PLAY]** again to stop.

**To fix one note later:** set the **MOTION/SLIDE/NOTE** switch to **NOTE**, hold that step's button **[1–16]**, and press the right key.

## 4. Save it

1. Press **[WRITE]**. The display asks **Where to write?**
2. Turn **PROGRAM/VALUE** to your user slot (81–100), and press **[WRITE]**. The display shows **Complete**. The sound, tempo and sequence are all saved in the Program.

## Optional: a slide into bar 1

1. Set **MOTION/SLIDE/NOTE** to **SLIDE**.
2. Press button **[16]**: the last C slides into the first C of the next loop.
3. Set the slide length in **PROGRAM EDIT → [5]** (PORTAMENTO) → **Slide Time**.

## Optional: let the Octatrack play it (theoretical)

The monologue isn't in the current rig. This is how it would join the DIN rig: the Octatrack plays the bassline from a MIDI track and keeps the tempo.

```routing
monologue-in-the-din-rig
```

1. Connect a spare splitter output to the monologue's **MIDI IN** with a 5-pin DIN cable.
2. On the monologue, press **EDIT MODE** until the display shows **GLOBAL EDIT**, then press **button 6** (GLOBAL 4) and set:
   - **MIDI Ch:** **13**.
   - **Clock Source:** **Auto (MIDI)**, so it follows the Octatrack's clock whenever one arrives.
   - **En Rx Transport:** **On**, so start and stop follow the Octatrack.
   - **MIDI Route:** **USB+MIDI**, so the DIN port is used.

   GLOBAL EDIT settings save themselves when you change page.
3. On the Octatrack, give a free MIDI track channel **13**: press **[MIDI]**, then **[TRACK 3]**, double-press **[SRC]** for NOTE SETUP, set **CHAN** to **13** and press **[YES]**. Program the C–F–G–C bassline on that track.
4. Press **[PLAY]** on the Octatrack.

> **Check:** channel 13 is chosen to stay clear of the Octatrack's audio track channels (1–8), its AUTO CHANNEL and the theoretical minilogue on 12. Any free channel works if the two ends match.

---

*Source: Korg monologue Owner's Manual (E3). "Playing the Sequencer", "Basic Parameter Editing", "Sequencer" (step recording and step edit), "SEQ EDIT mode", "How to enter the Edit mode" and "GLOBAL EDIT mode" (GLOBAL 4). Octatrack MKII User Manual, sections 8.7.2, 8.7.3, 15.1 and 15.4.2.*
