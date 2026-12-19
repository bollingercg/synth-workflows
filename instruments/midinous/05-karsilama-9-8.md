# Build a 9/8 Hijaz riff

This builds a one-bar **9/8** riff in A **Hijaz** (A, B♭, C♯, D, E, F, G). **Karsilama** is a Turkish rhythm whose nine eighth notes group **2 + 2 + 2 + 3**.

**The puzzle:** in Midinous, time is distance. A loop of single-square hops on a square grid always has an **even** number of hops, so 9 can't close. The fix is a **Portal** Point: its outgoing Path takes no time. Ten Points around a 3 × 2 rectangle, with one muted Portal, make a 9-eighth loop.

```
 A   B♭  C♯  D      start at the top-left A, go clockwise
 ◇               E
 A   B♭  C♯  D      ◇ = muted Portal (silent, jumps instantly)
```

| Order | Point | Note (MIDI) |
|---|---|---|
| 1–4 | top row, left to right | A 57 · B♭ 58 · C♯ 61 · D 62 |
| 5 | right side | E 64 |
| 6–9 | bottom row, right to left | D 62 · C♯ 61 · B♭ 58 · A 57 |
| 10 | left side | muted Portal: no note, no wait |

## 1. Set the timing

New document (**Ctrl + N**). Set the tempo to **240**, so one grid square is an **eighth** note at the loop's tempo (eighth = 240).

## 2. Place and connect

1. Place the 10 Points as in the diagram, one grid square apart, and connect them clockwise with Paths, back to the first A.
2. Set the 9 note Points' **Note** values from the table.
3. Select the left-side Point. In Point Properties, set its style to **Portal** and mute it.
4. Press **Space**. The Traveler takes 9 even steps per lap; the hop out of the Portal is instant.

> **Check:** the manual says a Point "can be muted, set as a pass-through, and set to start at the same time", but not explicitly that Portal and Muted combine. If they don't, make the Portal Point's note a repeat of A: you'll hear a doubled A on the downbeat instead of a gap.

## 3. Play it out

Connect `Midinous Port` to the minilogue or monologue as in *Build the 4-bar ska bass*.

---

*Source: Midinous User Manual 1.2.1.0: Point styles, grid and tempo. Groove: The Drummer's Bible, 2nd ed., p. 137.*
