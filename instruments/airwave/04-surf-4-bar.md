# Surf with a hand tremolo

Your right hand holds surf chords on the **ROLI Piano**, one per bar: **Am – G – F – E** at 160 BPM. Your **left hand** controls the tremolo, so the chords pulse faster or slower as you raise your hand, like a surf guitarist digging in.

| Bar | Chord | Keys to hold together |
|---|---|---|
| 1 | Am | A, C, E |
| 2 | G | G, B, D |
| 3 | F | F, A, C |
| 4 | E | E, G♯, B |

Play all four chords in the octave **below middle C**, so each one sits just under the last.

## 1. Set up Bitwig

1. Set up the ROLI Piano and a **Polysynth** track at **160 BPM**, as in *Skank with a hand filter*, step 1. Give the sound a long sustain.
2. Add a **Tremolo** device after Polysynth, then a **Reverb** with a long decay and about 40% mix.

> **Check:** the device names depend on your Bitwig version. Any tremolo and reverb will do.

## 2. Map the gestures

1. Start the driver with only Raise, and MIDI-learn **Raise (CC26)** to the Tremolo's **rate**:

   ```bash
   cd ~/git/airwave && uv run python -m airwave --gestures raise
   ```

2. Restart with only Glide, and MIDI-learn **Glide (CC24)** to the Tremolo's **depth**:

   ```bash
   uv run python -m airwave --gestures glide
   ```

3. Restart with both: `uv run python -m airwave --gestures raise,glide`.

## 3. Play

1. Right hand: one chord per bar.
2. Left hand: start low for a slow wobble, and raise it through bars 3–4 so the E chord shimmers fast before the loop drops back to Am. Slide sideways for more or less depth.

---

*Source: the airwave project README and GLOSSARY (`~/git/airwave`).*
