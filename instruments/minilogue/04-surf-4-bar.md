# Make a surf tremolo part

This is the chord part of a 4-bar, 160 BPM **surf** loop. Surf is early-1960s instrumental rock: trebly guitar in heavy reverb, fast **tremolo picking** and a driving beat at about **160 BPM**. The chords walk down **Am – G – F – E**, one per bar; the E **major** chord (with G♯) pulls hard back to Am.

Surf guitarists pick each chord as fast as they can. Here the sequencer plays a chord **on every beat**, and a fast **square-wave LFO** chops the filter, so each chord shudders like tremolo picking.

| Bar | Chord | Keys to hold together |
|---|---|---|
| 1 | Am | A, C, E |
| 2 | G | G, B, D |
| 3 | F | F, A, C |
| 4 | E | E, G♯, B |

Play all four chords in the octave **below middle C**, so each one sits just under the last.

## Before you start

Start from an initialized Program in a user slot. See *Init a program*.

## 1. Shape a surf sound

1. **Voice mode:** press **[1]** (POLY), as in *Make a Merseybeat strum*.
2. **VCO 1:** SAW wave. **AMP EG:** ATTACK 0, DECAY about halfway, SUSTAIN about halfway, RELEASE short.
3. **FILTER:** CUTOFF about two-thirds, RESONANCE low. Bright, like a trebly guitar.

## 2. The tremolo LFO

1. **LFO WAVE:** square. **LFO TARGET:** CUTOFF.
2. **Sync it to the tempo:** in PROGRAM EDIT mode, set **LFO BPM Sync** to **On**. **RATE** now steps through note values (4, 2, 1 … 1/32, 1/64) instead of turning smoothly.
3. **RATE:** **1/16**, four pulses per beat. **INT:** about halfway.

## 3. Set the sequencer and step-record

1. **SEQ EDIT:** BPM **160.0**, Step Length **16**, Step Resolution **1/4**, Default Gate Time about **90%**.
2. **[REC]**, then step-record each chord four times: Am ×4, G ×4, F ×4, E ×4.
3. **[PLAY]**.

## 4. Space

The minilogue has a **delay**, not a reverb. Set DELAY **TIME** short, **FEEDBACK** about a third, and turn the output routing to send the voice through it. A short, splashy delay stands in for spring reverb.

## 5. Save it

**[WRITE]**, choose your user slot (101–200), **[WRITE]** again.

---

*Source: Korg minilogue Owner's Manual (E5): "Voice modes", "LFO", "LFO BPM Sync", "Delay", "Sequencer" and "SEQ EDIT mode".*
