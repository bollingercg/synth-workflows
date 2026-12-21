# Strum Merseybeat chords

Play the strummed chords of a 4-bar, 140 BPM **Merseybeat** loop on the ROLI Piano: a full chord **on every beat**, following **I – vi – IV – V** (C – Am – F – G).

| Bar | Chord | Keys to hold together |
|---|---|---|
| 1 | C | C, E, G |
| 2 | Am | A (below C), C, E |
| 3 | F | C, F, A |
| 4 | G | B (below C), D, G |

**Where to send it:** the chords include a minor (Am), so they need a synth that plays real chords. The **minilogue** (4 voices) is the best hardware target. The Digitakt's chord-stab trick from the ska song can only play major chords.

## 1. Route the piano to the minilogue

**Directly:** piano **MIDI Out** → minilogue **MIDI IN**.

```routing
roli-piano-to-minilogue
```

**Or through the computer**, with both on USB:

```routing
roli-piano-to-minilogue-via-computer
```

```bash
aconnect -l
aconnect "ROLI Piano" "minilogue"
```

> **Check:** copy the exact client names from `aconnect -l`. Set the minilogue's MIDI channel (GLOBAL EDIT mode) to the channel the piano sends on, and use the piano's single-channel (non-MPE) mode. See *Connect as a MIDI controller*.

## 2. Set up the sound

On the minilogue, use a POLY strum sound such as the one from *Make a Merseybeat strum*, step 1.

## 3. Play along

1. Start the drums: the Digitakt's or Riddim's *Make a Merseybeat song* pattern, without its chord tracks.
2. Play each chord **on every beat**, four times per bar. Let each ring almost to the next beat.

For a bigger sound, add the bass note with your left hand on beat 1: C, then A, then F, then G, an octave below.

## Optional: swing

The chords land on the beats, so **the swing comes from the drums**, not from this part. Use a shuffled drum pattern, such as the Digitakt or Riddim *Make a Merseybeat song* with its optional swing.

Play each chord exactly on the beat. Your ear will pull the strum into the drums' lilt. If you add left-hand bass notes, keep them on the beat as well.

---

*Source: ROLI Piano FAQs, roli.com. Korg minilogue Owner's Manual (E5), "Voice modes".*
