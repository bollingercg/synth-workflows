# Connect and play

The MeeBlip triode is a small monophonic analog synth with no keys and no sequencer: something else plays it over MIDI. It has two oscillators plus a sub-oscillator, a low-pass filter, decay envelopes and an LFO.

## 1. Connect it

The triode needs three cables:

- **MIDI:** a 5-pin DIN cable into its **MIDI IN**. It has no MIDI OUT and no USB.
- **Power:** 9 V DC, 300 mA, 2.1 mm barrel, centre positive.
- **Audio:** a **stereo** 3.5 mm cable from its output to a stereo input, or stereo headphones. A mono cable won't work properly.

Flip the power switch on the back panel to the right. The power LED blinks whenever MIDI notes arrive, which is a quick way to check the cable.

## 2. Set the MIDI channel

The triode only listens on channels **1–8**.

1. Hold the **MIDI SET** button on the back panel until the LED blinks, then release it.
2. Move the front-panel knob for the channel you want.
3. The LED blinks quickly to confirm. The channel is kept when the power is off.

> **Check:** the Quick Start says to move "one of the control knobs corresponding to channels 1 to 8" but doesn't say which knob is which channel. Try the knobs in panel order, left to right, and confirm by playing notes on the new channel.

## 3. What it responds to

- **Notes**, with **velocity** feeding the filter envelope: play harder for a brighter note.
- **Pitch bend** (±3 semitones) and the **mod wheel** (CC1), which sets LFO depth.
- **Control changes** for every knob and switch, plus a few settings with no knob:

| CC | Parameter | CC | Parameter |
|---|---|---|---|
| 48 | LFO depth | 56 | Filter accent (MIDI only) |
| 49 | LFO rate | 57 | Filter envelope modulation (MIDI only) |
| 50 | Oscillator detune | 58 | Oscillator pulse width (MIDI only) |
| 51 | Glide | 59 | Filter attack (MIDI only) |
| 52 | Filter resonance | 60 | Amplitude attack (MIDI only) |
| 53 | Filter cutoff | 64 | Envelope sustain (switch) |
| 54 | Filter decay | 65 | Sub-oscillator (switch) |
| 55 | Amplitude decay | 66 | PWM sweep (switch) |
| | | 67 | LFO destination, oscillators or filter (switch) |
| | | 68 | Oscillator wave, pulse or sawtooth (switch) |
| | | 69 | LFO randomize (switch, MIDI only) |
| | | 70 | LFO note retrigger (switch, MIDI only; on by default) |

For a switch, values 0–63 mean off and 64–127 mean on.

**No tempo sync:** the triode has no arpeggiator or sequencer, and the Quick Start lists nothing that follows MIDI clock, so its LFO runs at its own speed. Clock on the same cable does no harm: the firmware changelog notes a fix so the triode "plays nicely with MIDI clock".

## 4. A first sound

1. Set **SUSTAIN** off, so each note decays on its own: a plucky bass.
2. Turn **REZ** (resonance) up and sweep **CUTOFF** while a note repeats. Fully up, REZ makes the filter squelch.
3. Turn on **SUB OSC** for an extra square wave an octave below.
4. Set **DETUNE** just off 12 o'clock for a thicker sound; at 12 o'clock the two oscillators are in tune.

## Optional: wavetable mode

Hold **MIDI SET** while switching the triode on. The LED flashes quickly to show it has switched firmware. The **WAVEFORM** switch now picks wavetable bank A, B or C, and the **GLIDE** knob picks one of 8 waveforms in that bank (sawtooths, FM, bit-reduced, chip and video-game tones).

> **Check:** the Quick Start doesn't say how to leave wavetable mode. Switching off and on without holding MIDI SET most likely returns to the normal firmware.

## In the current rig: through the Digitakt

The Digitakt plays the triode over MIDI and takes its audio.

```routing
triode-through-the-digitakt
```

The notes come from one of the Digitakt's MIDI tracks (9–16), set to the triode's channel.

> **Check:** the triode's channel in this rig, and that the MIDI cable is in the Digitakt's MIDI OUT rather than its MIDI THRU, aren't recorded. THRU only copies what arrives at the Digitakt's MIDI IN, so the Digitakt's own tracks wouldn't play the triode from there.

## Optional: let the Octatrack play it (theoretical)

This is how the triode would join the DIN rig instead: an Octatrack MIDI track plays it through a spare splitter output.

```routing
triode-in-the-din-rig
```

1. Connect a spare splitter output to the triode's **MIDI IN** with a 5-pin DIN cable.
2. Set the triode to channel **8** (step 2 above).
3. Free channel 8 on the Octatrack: its audio tracks use channels 1–8. Press **[PROJ]**, open **MIDI** → **CHANNELS**, select audio track 8's **TRIG CHANNEL** and turn it down to **OFF**.
4. Give a free MIDI track channel 8: press **[MIDI]**, then **[TRACK 4]**, double-press **[SRC]** for NOTE SETUP, set **CHAN** to **8** and press **[YES]**.
5. Program a bassline on that track and press **[PLAY]**. The triode plays it; its LFO keeps its own speed, since it doesn't follow clock.

> **Check:** with audio track 8's TRIG CHANNEL off, that track can no longer be played or controlled over MIDI. Pick a different audio track if track 8 needs it.

---

*Source: MeeBlip triode Quick Start Instructions, firmware 1.0 (Quick Start guide V1.01, meeblip.com support page): connections, MIDI channel, MIDI response and CC table, controls, wavetable mode. Pitch bend range, channel memory and MIDI clock handling from the triode firmware changelog (github.com/MeeBlip/meeblip-triode, V1.01, V1.10 and V1.20). Octatrack MKII User Manual, sections 8.7.3, 15.1 and 15.4.2. Digitakt User Manual OS1.50, sections 3.2 and 5.3.2.*
