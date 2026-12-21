# Make a 4-bar ska song

This workflow builds a 4-bar loop at **140 BPM** with the three core ska parts:

| Group | Part | What it plays |
|---|---|---|
| A | Drums | the grid below |
| B | Bass | one root note per beat, following the chords |
| C | Keys | the **skank**: short chord stabs on every "and" (the offbeats) |

**The beat** (16 steps, one bar; see also *Drum grooves*):

```groove
ska
```

Count each bar as **1 & 2 & 3 & 4 &**. Ska lives on the **&**.

The chords are **I – IV – V – I**, one per bar. In C major that is **C – F – G – C**.

## Before you start

Start from an empty project. See *Find a clear bank*.

## 1. Set tempo, timing and length

1. **Tempo.** Hold **TEMPO** and type **1 4 0** on the pads. Or press **TEMPO** and turn **knob X** until the display shows 140.
2. **Note interval.** Press **TIMING** and turn **knob X** to **1/8**. Eighth notes are enough for ska offbeats.
3. **Quantize.** While still in TIMING, press **−** to choose quantize, so recorded notes snap to the 1/8 grid.
4. **Pattern length.** Hold **RECORD** and press **+** until the display shows 4 bars. A new pattern starts at 1 bar (`len:1`).

> **Check:** the guide doesn't say how many bars each **+** press adds. Watch the display rather than counting presses.

The metronome plays while recording by default, so you'll hear the count.

## 2. Group A: drums

1. Press **SOUND**, then group **A**.
2. Load the sounds:
   - **Pad 1:** a kick. Press pad 1, then **−/+** to browse. Kicks are sounds 1–99.
   - **Pad 2:** a snare (sounds 100–199).
   - **Pad 3:** a hi-hat (sounds 200–299).

   Hold **SHIFT** with **−/+** to jump in tens. Or hold **SOUND** and type the sound's number.
3. **Record the kick.** Press **RECORD**, then **PLAY**. You hear a four-beat count-in, then recording starts. Tap the kick on **1** and **3** of every bar. The pattern loops, so keep going until all 4 bars are filled.
4. Keep looping and add the snare on **2** and **4**.
5. Keep looping and add the hi-hat on every **&**.
6. Press **PLAY** to stop.

**Mistakes:**
- **SHIFT + B** undoes.
- To wipe one pad's notes, stop playback, then hold **ERASER** and press the pad until **TRK** blinks.

## 3. Group B: walking bass

1. Press **SOUND**, then group **B**. Press pad 1 and choose a bass sound (400–499).
2. With pad 1 selected, press **KEYS**. The 12 pads now play that sound chromatically, one octave. Hold **KEYS** and press **−/+** to move the octave.
3. Find the root note by ear. Then:
   - 5 semitones (5 pads) up is the **IV**.
   - 7 semitones (7 pads) up is the **V**.

   > **Check:** the guide doesn't say which pad is the lowest note in KEYS mode. Play the pads in order and listen.
4. Press **RECORD**, then **PLAY**, and play one note per beat:
   - Bar 1: root
   - Bar 2: IV
   - Bar 3: V
   - Bar 4: root
5. Press **PLAY** to stop.

## 4. Group C: the skank

1. Press **SOUND**, then group **C**. Press pad 1 and choose a keys sound (500–599). Organ or piano tones suit ska.
2. Press **KEYS** to play it chromatically.
3. Press **RECORD**, then **PLAY**. Play a short stab on every **&** only, never on the numbers. Follow the same chord per bar as the bass.

   Press two or three pads together for a fuller chord: root, plus 4 and 7 semitones up for a major chord.

## 5. Keep it

The Riddim stores your work as you go. The guide has no separate save step.

To snapshot the loop as a **scene**, press **SHIFT + MAIN**. This saves the current patterns as a scene and makes a new scene that copies it, so you can keep changing the copy.

## Optional dub touch

Press **FX**, raise the fader, and use **−/+** to pick **delay**. A little delay on the skank (group C) is classic.

## Optional: toast over it with ting

ting, the handheld mic that comes with the EP-40, plugs straight into its audio input, ready for a toast or a chant over the skank.

```routing
ep-40-with-ting
```

1. Put 2 AAA batteries in ting (or power it over USB-C) and check that it lights up.
2. Plug ting's curly 3.5 mm cable into the EP-40's **audio input**.
3. Push the handle on ting's left side to open the mic, and speak while the pattern plays.
4. On the EP-40, in main, **knob X** sets ting's input volume and **knob Y** sends it through the EP-40's effects, for a dub echo on the voice.
5. On ting, the **orange** button changes its own voice effect (echo, echo + spring, pixie, robot). The **white** button plays a sample and the **green** button picks which one.

> **Check:** if ting is too quiet, the guide says to remove its bottom cover and turn up the green trimmer inside.

## Optional: let the Octatrack play it (theoretical)

The EP-40 isn't in the current rig. This is how it would join the DIN rig: an Octatrack MIDI track plays its pads, and the Octatrack's clock sets its tempo.

```routing
ep-40-in-the-din-rig
```

1. Connect a spare splitter output to the EP-40's **MIDI IN** with a 3.5 mm TRS-to-DIN MIDI cable.
2. Press **SHIFT + ERASER** for system settings, and set:
   - **125**: receive and send on MIDI channel **15** (codes 111–126 are channels 1–16).
   - **101**: **MIDI clock in**, so the EP-40 follows the Octatrack's tempo.
3. On the Octatrack, give a free MIDI track channel **15**: press **[MIDI]**, then **[TRACK 6]**, double-press **[SRC]** for NOTE SETUP, set **CHAN** to **15** and press **[YES]**. Its notes 36–83 play the EP-40's pads in groups A–D.
4. Press **[PLAY]** on the Octatrack.

> **Check:** the guide doesn't say whether the EP-40's TRS MIDI jack is type A or type B, or whether it responds to start/stop. If no notes arrive, try the other TRS adaptor type.

---

*Source: Teenage Engineering EP-40 guide v2.6: get started, play and record, functions (timing), modes, effects, hardware overview (1.1, 1.2), how-to (12.2 connect ting, 12.10–12.11 MIDI) and system (14, 14.2). Octatrack MKII User Manual, sections 8.7.2, 8.7.3, 15.1 and 15.4.2.*
