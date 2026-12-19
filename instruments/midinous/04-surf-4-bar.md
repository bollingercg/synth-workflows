# Build the surf bass

This builds the bass of a 4-bar, 160 BPM **surf** loop. Surf is early-1960s instrumental rock with a driving beat. The chords walk down **Am – G – F – E**, and the bass bounces **root, fifth, octave, fifth** on each beat.

It uses the **same square of 16 Points** as *Build the Merseybeat bass*, one side per bar. Only the notes change.

```
 A  E  A  E  G      start at the top-left A, go clockwise
 B           D
 E           G
 B           D
 E  C  F  C  F
```

| Bar | Side of the square | Notes (MIDI number) |
|---|---|---|
| 1 | top row, from the top-left corner | A 33 · E 40 · A 45 · E 40 |
| 2 | right side, from the top-right corner down | G 31 · D 38 · G 43 · D 38 |
| 3 | bottom row, from the bottom-right corner left | F 29 · C 36 · F 41 · C 36 |
| 4 | left side, from the bottom-left corner up | E 28 · B 35 · E 40 · B 35 |

## Build it

1. Open your Merseybeat bass document and **Save As** a new name.
2. Set the tempo to **160**.
3. With the Select Tool (**Q**), change each Point's **Note** to the table above. **+ / −** nudges by 1; **Shift** by 5; **Ctrl + Shift** by 12.
4. Press **Space**.

> **Check:** MIDI notes 28 and 29 (low E and F) are very low. If your synth can't reach them, add 12 to every note.

---

*Source: Midinous User Manual 1.2.1.0. Pages 16, 21, 23, 29–30, 40–41.*
