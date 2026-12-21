# Skank with a hand filter

Your right hand plays the ska skank on the **ROLI Piano**: a chord on every "and", **I – IV – V – I** (C, F, G, C), 140 BPM. Your **left hand floats above the keys**, and the Airwave turns its height into the filter: low hand dark, high hand bright.

**Why it goes through Bitwig:** the airwave driver sends fixed CCs (Raise left = **CC26**). Hardware synths listen for their own CC numbers (the Digitakt's filter is **CC74**). Bitwig maps any CC to any knob, so the sound is a Bitwig instrument here.

## 1. Set up Bitwig

```routing
airwave-hand-filter
```

1. Connect the ROLI Piano and start the Airwave driver. See *Connect as a MIDI controller* on both.
2. Set the project tempo to **140**.
3. Make an instrument track with **Polysynth**, or any synth. Shape a short stab: fast attack, short decay, no sustain.
4. Record-arm the track. Choose the ROLI Piano as the note input.

## 2. Map left-hand Raise to the filter

1. Restart the driver with only Raise:

   ```bash
   cd ~/git/airwave && uv run python -m airwave --gestures raise
   ```

2. In Polysynth, right-click the filter **cutoff** knob and choose MIDI learn.
3. Lift and lower your **left** hand above the keys. Bitwig learns **CC26**.
4. If it learned **CC27**, the right hand moved. Try again with the right hand flat on the keys.

## 3. Play

1. Turn on Bitwig's metronome and start recording.
2. Right hand: a chord on every "and". **C–E–G** in bar 1, **F–A–C** in bar 2, **G–B–D** in bar 3, **C–E–G** in bar 4.
3. Left hand: start low (dark), and rise through bar 3 to open the filter, then drop back for bar 4.
4. Bitwig records the notes and the CC26 movement together. Edit either later.

## Optional: Grasp for an effect

Map **Grasp (CC21)** to a delay's mix. Close your left hand into a fist for an echo on the last chord.

---

*Source: the airwave project README and GLOSSARY (`~/git/airwave`). Digitakt User Manual OS 1.54, Appendix B (filter frequency CC74, confirmed on the Digitakt over USB; see *Connect to the computer by USB*).*
