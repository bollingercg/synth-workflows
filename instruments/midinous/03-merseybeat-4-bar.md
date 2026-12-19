# Build the Merseybeat bass

This builds the bass of a 4-bar, 140 BPM **Merseybeat** loop: the early-1960s Liverpool "beat" sound. The chords are **I – vi – IV – V** (C – Am – F – G), and the bass bounces **root, fifth, octave, fifth** on each beat.

It uses the **same square of 16 Points** as *Build the 4-bar ska bass*, one side per bar, so the loop closes in one beat. Only the notes change.

```
 C  G  C  G  A      start at the top-left C, go clockwise
 D           E
 G           A
 D           E
 G  C  F  C  F
```

| Bar | Side of the square | Notes (MIDI number) |
|---|---|---|
| 1 | top row, from the top-left corner | C 36 · G 43 · C 48 · G 43 |
| 2 | right side, from the top-right corner down | A 33 · E 40 · A 45 · E 40 |
| 3 | bottom row, from the bottom-right corner left | F 29 · C 36 · F 41 · C 36 |
| 4 | left side, from the bottom-left corner up | G 31 · D 38 · G 43 · D 38 |

The roots fall C → A → F, then step up to G, the walk-down that the I – vi – IV – V loop is known for.

## Fastest way: copy the ska bass

1. Open your ska bass document (**Ctrl + O**) and **Save As** a new name, so the ska version stays as it was.
2. Press **Q** (Select Tool), click each Point in turn, and change its **Note** to the table above. **+ / −** nudges by 1; **Shift** by 5; **Ctrl + Shift** by 12.
3. Set **Duration** to about **0.4** on all 16, for a tighter, punchier bounce.
4. Press **Space**.

## From scratch

Follow *Build the 4-bar ska bass*, steps 1–4, with the notes from this table.

> **Check:** MIDI note 29 (the low F) is very low. If your synth can't reach it, add 12 to every note.

## Optional: swing

This bassline has **no offbeats to swing**: every note lands on a beat, one grid square apart. Midinous has no swing setting; timing is distance.

**For a shuffle:** keep the bass straight and send Midinous's clock to a drum machine with a shuffled hi-hat (see *Build the 4-bar ska bass*, "Optional: sync the drums"). A straight bass on the beat sits inside the shuffle.

**To experiment:** the Toolbox's **triplet grid** button swaps the quarter-note grid for triplet spacing, so you can place Points on triplet positions.

---

*Source: Midinous User Manual 1.2.1.0. Pages 16, 21, 23, 29–30, 40–41.*
