# Merseybeat with a hand filter

Your right hand strums Merseybeat chords on the **ROLI Piano**, on every beat: **C – Am – F – G**, one per bar, 140 BPM. Your **left hand** floats above the keys and opens the filter with **Raise (CC26)**, as in *Skank with a hand filter*.

| Bar | Chord | Keys to hold together |
|---|---|---|
| 1 | C | C, E, G |
| 2 | Am | A (below C), C, E |
| 3 | F | C, F, A |
| 4 | G | B (below C), D, G |

## 1. Set up

Do *Skank with a hand filter*, steps 1–2: Bitwig at 140 BPM, a Polysynth track fed by the ROLI Piano, and left-hand Raise mapped to the filter cutoff. For this song, give the sound a longer decay and some sustain, so the chords ring like a strummed guitar.

## 2. Add Glide for a wah

Merseybeat guitars often used tone controls for colour. Map **Glide (left hand, CC24)** to the filter **resonance**:

1. Restart the driver with only Glide:

   ```bash
   cd ~/git/airwave && uv run python -m airwave --gestures glide
   ```

2. In Polysynth, right-click **resonance**, choose MIDI learn, and move your left hand along the keys.
3. Restart with both gestures:

   ```bash
   uv run python -m airwave --gestures raise,glide
   ```

Glide starts at 64 wherever your hand first appears, so begin with the hand in the middle.

## 3. Play

1. Turn on the metronome and record.
2. Right hand: each chord **on every beat**, four per bar.
3. Left hand: low and still for bars 1–2, then lift and slide toward the high keys through bar 4. The filter opens and rings into the loop's turnaround.

## Optional: swing

Bitwig can shuffle the whole project with its **groove** settings: a shuffle amount, and a rate (eighths for this song).

1. Turn on the project groove, and set the shuffle **rate to 1/8**.
2. Raise the **shuffle amount** until the hi-hat lilts. Recorded clips play back with the shuffle; your notes aren't moved.

The strummed chords land on the beats, so they don't move. The groove only shifts offbeat notes, such as a drum part's "and"s.

> **Check:** Bitwig's groove controls sit in the transport bar or the Groove panel, depending on the version.

---

*Source: the airwave project README and GLOSSARY (`~/git/airwave`).*
