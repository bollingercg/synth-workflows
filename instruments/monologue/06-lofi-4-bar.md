# Make a lo-fi bassline

This is the bass of a 4-bar, 80 BPM **lo-fi hip-hop** loop: slow, dusty beats under jazzy **seventh chords**. The chords are **ii – V – I – vi** (Dm7 – G7 – Cmaj7 – Am7), one per bar, and the bass leaves a gap on beat 2 so the snare can speak.

| Bar | Chord | Steps | Notes |
|---|---|---|---|
| 1 | Dm7 | 1–4 | D, rest, D, low A |
| 2 | G7 | 5–8 | low G, rest, low G, D |
| 3 | Cmaj7 | 9–12 | C, rest, C, low G |
| 4 | Am7 | 13–16 | low A, rest, low A, E |

The C, D and E are neighbours; the low G and low A sit just **below** that C. Each bar's last note sits right next to the next bar's root, so the line walks itself around the loop.

## Before you start

Start from an initialized Program in a user slot. See *Init a program*.

## 1. Shape a soft, deep bass

Start from the round bass in *Make a 4-bar ska bassline*, step 1, then soften it:

1. **VCO 1:** triangle wave. Keep **VCO 2** low in the MIXER.
2. **FILTER:** CUTOFF about a quarter, RESONANCE low.
3. **EG:** ATTACK just above 0 and a longer DECAY, so notes swell rather than pluck.
4. **DRIVE:** a little, for tape-like warmth.

## 2. Set tempo and step length

In **SEQ EDIT** (see *Make a 4-bar ska bassline*, step 2):

- **BPM:** **80.0**
- **Step Length:** **16**
- **Step Resolution:** **1/4**
- **Default Gate Time:** about **75%**

Leave **Swing** at 0%: every step is a beat here, and the drums carry the swing.

## 3. Step-record the bassline

1. With the sequencer stopped, press **[REC]**.
2. Play the 16 steps in order, releasing each key to move on. For a **rest**, press **[REST]**.
3. Press **[PLAY]** to hear the four bars.

## 4. Save it

Press **[WRITE]**, choose your user slot (81–100), and press **[WRITE]** again.

## Optional: tape wobble

Set the **LFO** to a triangle wave, **MODE** to **SLOW** and **TARGET** to **PITCH**. Turn **INT** up until the pitch just starts to drift, like a tired cassette, then back off a touch.

---

*Source: Korg monologue Owner's Manual (E3). "Sequencer" (step recording and rests), "SEQ EDIT mode" and "LFO". The bassline was written for this app.*
