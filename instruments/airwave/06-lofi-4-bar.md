# Lo-fi with a hand filter

Your right hand plays slow **lo-fi hip-hop** chords on the **ROLI Piano** at 80 BPM: **Dm7 – G7 – Cmaj7 – Am7**, one per bar. Your **left hand** floats above the keys. Raising it opens the filter, and moving it sideways bends the sound like a worn tape.

| Bar | Chord | Notes, low to high | The bass plays |
|---|---|---|---|
| 1 | Dm7 | F, A, C | D |
| 2 | G7 | F, B, D | G |
| 3 | Cmaj7 | E, G, B | C |
| 4 | Am7 | E, G, C | A |

Start on the **F below middle C**. The lowest note only ever moves between that F and the E next to it.

## 1. Set up Bitwig

1. Set up the ROLI Piano and a **Polysynth** track at **80 BPM**, as in *Skank with a hand filter*, step 1. Use a soft sound: long decay, low sustain, and the filter nearly closed.
2. Add a **Chorus** device after Polysynth.

> **Check:** the device names depend on your Bitwig version. Any chorus will do.

## 2. Map the gestures

1. Start the driver with only Raise, and MIDI-learn **Raise (CC26)** to Polysynth's filter **cutoff**:

   ```bash
   cd ~/git/airwave && uv run python -m airwave --gestures raise
   ```

2. Restart with only Glide, and MIDI-learn **Glide (CC24)** to the chorus **depth**:

   ```bash
   uv run python -m airwave --gestures glide
   ```

3. Restart with both: `uv run python -m airwave --gestures raise,glide`.

## 3. Play

1. Right hand: each chord on **beat 1**, then again, softer, on the **"and" of 3**.
2. Left hand: stay low for the muffled, next-room sound. Rise slowly through bar 3 so Cmaj7 opens up, then sink back through Am7.
3. Slide sideways for more or less wobble. Glide starts at 64 wherever your hand first appears, so begin with the hand in the middle.

---

*Source: the airwave project README and GLOSSARY (`~/git/airwave`). The chords were written for this app.*
