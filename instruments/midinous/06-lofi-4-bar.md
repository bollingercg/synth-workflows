# Build the lo-fi bass

This builds the bass of a 4-bar, 80 BPM **lo-fi hip-hop** loop: slow, dusty beats under jazzy **seventh chords**. The chords are **ii – V – I – vi** (Dm7 – G7 – Cmaj7 – Am7), one per bar, and the bass leaves a gap on beat 2 so the snare can speak.

It uses the square from *Build the 4-bar ska bass*, one side per bar, but with only **12 Points**. **A rest is just a longer Path:** leave a grid square empty, and the Traveler takes two beats to cross it.

```
 D  ·  D  A  G      start at the top-left D, go clockwise
 E           ·
 A           G      · = an empty square (a rest)
 ·           D
 A  G  C  ·  C
```

| Bar | Side of the square | Notes (MIDI number) |
|---|---|---|
| 1 | top row, from the top-left corner | D 38 · rest · D 38 · A 33 |
| 2 | right side, from the top-right corner down | G 31 · rest · G 31 · D 38 |
| 3 | bottom row, from the bottom-right corner left | C 36 · rest · C 36 · G 31 |
| 4 | left side, from the bottom-left corner up | A 33 · rest · A 33 · E 40 |

Each bar's last note sits right next to the next bar's root, so the line walks itself around the loop.

## Build it

1. Start from a clean project (see *Start a clean project*) and set the tempo to **80**.
2. Press **W** (Place Tool) and **1** (Note Points), and place the 12 Points. Place the top-left **D** first: the first Point is the Starting Point.
3. Press **E** (Path Tool) and link them clockwise. The second Point of each side is **two squares** from its corner. Finish with a Path from the E back to the first D.
4. Press **Q** (Select Tool) and set each Point's **Note** from the table, and its **Channel** to the synth's.
5. Set **Duration** to about **0.9**, so the notes lean into each other.
6. Send it to the synth as in *Build the 4-bar ska bass*, step 4, and press **Space**. The Traveler goes round once every 4 bars.

> **Check:** MIDI notes 31 and 33 (low G and A) are very low. If your synth can't reach them, add 12 to every note.

## Make it generative

Set **Probability** to about 60 on the last Point of each side. The walking note sometimes drops out, so the loop never feels quite the same twice.

---

*Source: Midinous User Manual 1.2.1.0. Pages 14, 16, 21, 23–25, 29–30, 40–41. The bassline was written for this app.*
