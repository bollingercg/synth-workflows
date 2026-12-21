# Sequence the 4-bar ska bass

The KeyStep plays the **walking bass** from the 4-bar, 140 BPM ska loop on the other instruments, sent to a bass synth such as the **monologue**. One note per beat, **I – IV – V – I** (C, F, G, C), 16 steps at quarter notes.

| Bar | Chord | Steps | Notes |
|---|---|---|---|
| 1 | C (I) | 1–4 | C, E, G, A |
| 2 | F (IV) | 5–8 | F, A, C, D |
| 3 | G (V) | 9–12 | G, B, D, B |
| 4 | C (I) | 13–16 | C, G, E, C |

## 1. Connect the synth

```routing
keystep-32-to-monologue
```

1. Run a MIDI cable from the KeyStep's **MIDI Out** to the synth's **MIDI In**.
2. Set the KeyStep's MIDI channel to match the synth. Hold **[Shift]** and press the key marked with the channel number, for example **1**.

> **Check:** the monologue's MIDI channel is in its GLOBAL EDIT mode (GLOBAL 4 → MIDI Ch). Set both to the same number.

## 2. Tempo and step size

1. Set **Time Div** to **1/4**: one step per beat.
2. Tap **[Tap]** in time, or turn **Rate**, until you're near 140 BPM.
3. To land exactly on **140**: hold **[Shift]** and turn **Rate**. The tempo snaps to whole BPM. Turning Rate to 12 o'clock snaps to the nearest whole number; each step from there is 1 BPM, up to ±10.
4. Optional: hold **[Shift]** and press a key from **17–21** to set the note length (gate). A short gate makes the bass bounce.

## 3. Step-record the bassline

Start from a clear sequence (see *Clear a sequence*).

1. Press **[Record]**.
2. Play the 16 notes from the table, **one key at a time**. Lift your finger fully after each note: that moves to the next step.
3. Press **[Stop]**.
4. Press **[Play]** to hear it loop.

**Fix a note live:** while it plays, press **[Record]** and play the right note at the right moment. Notes snap to the nearest step and replace what's there. **[Shift] + [Play]** jumps back to step 1.

## 4. Change key without re-recording

Hold **[Shift]**, press **[Oct −]** to enter **Transpose** mode, and press a new root note. The whole bassline moves to that key.

## Optional: lock the drums to it

With the sync switches on Internal, the KeyStep is the **master clock**. It sends MIDI clock on MIDI Out and USB, and a clock pulse on Sync Out. A drum machine set to follow external clock stays in time with the bass.

```routing
keystep-32-master-clock
```

---

*Source: Arturia KeyStep User Manual v1.1.2. Sections 2.1.2, 2.2, 3.4, 4.2.1, 4.2.2 and 6.1.*
