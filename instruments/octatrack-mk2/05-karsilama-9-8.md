# Make a 9/8 Karsilama groove

**Karsilama** is a Turkish rhythm in **9/8**: nine eighth notes grouped **2 + 2 + 2 + 3**, a quick-quick-quick-slow lilt. Middle Eastern music usually plays over a **drone** rather than chord changes, so this is **one bar that loops**:

- **Mode:** A **Hijaz**: A, B♭, C♯, D, E, F, G. The jump from B♭ up to C♯ gives it the sound you know from "Miserlou".
- **Tempo:** eighth note = 240. Devices that count quarter notes are set to **120 BPM**.

**The trick:** at **TEMPO MULTIPLIER 1/2X** each Octatrack step is an **eighth**, so a **9-step** pattern is one bar of 9/8.

| Track | Part | Steps |
|---|---|---|
| 1–3 | Kick, snare, hi-hat | the grid below |
| 4 | Bass drone (PTCH −3, A) | 1, 3, 5, 7 |
| 5 | Riff | all 9, with a PTCH lock on each |

```groove
karsilama
```

| Eighth | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| Group | 1 | | 2 | | 3 | | 4 | | |
| Riff note | A | B♭ | C♯ | D | E | D | C♯ | B♭ | A |
| Semitones from C | −3 | −2 | +1 | +2 | +4 | +2 | +1 | −2 | −3 |

## 1. Set 9/8

1. Load an empty bank or project and set the tempo to **120**.
2. **[FUNC] + [PAGE]** → SCALE SETUP. Set **PATTERN SCALE** to **9** steps (the left number) with a total of **16**, and **TEMPO MULTIPLIER** to **1/2X**.

## 2. Program it

1. Put Flex machines on tracks 1–5, loaded as in *Make a 4-bar ska song*: drums, a bass note in C, a single reedy note in C.
2. **[RECORD]** for GRID RECORDING; tap the drum steps from the grid.
3. **T4:** trigs on 1, 3, 5, 7; hold all four and set **PTCH** to −3 (**[SRC]** page, knob A).
4. **T5:** trigs on all 9; hold each and set **PTCH** from the riff table.

## 3. Add space

On T5, put **Spring Reverb** or **Dark Reverb** on FX2 (see *Make a 4-bar surf song*, step 3).

## 4. Save

**[FUNC] + [PROJ]** for a quick save.

---

*Source: Elektron Octatrack MKII User Manual, OS 1.40C, section 12.15.1. Groove: The Drummer's Bible, 2nd ed., p. 137.*
