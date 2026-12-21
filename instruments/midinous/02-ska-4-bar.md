# Build the 4-bar ska bass

This builds the **walking bass** from the 4-bar, 140 BPM ska loop on the other instruments, and sends it to the **monologue** (or any synth): one note per beat, **I – IV – V – I** (C, F, G, C).

**The trick:** in Midinous, the length of a Path is time. A straight line of 16 Points would take **15 beats** to jump back from the last Point to the first. So place the 16 Points around a **square**, one side per bar, and the loop closes in one beat.

```
 C  E  G  A  F      start at the top-left C, go clockwise
 C           A
 E           C
 G           D
 C  B  D  B  G
```

Each bar starts on a corner. Each Point is one grid square from the next, and the last C (just below the start) is one square from the first.

| Bar | Side of the square | Notes (MIDI number) |
|---|---|---|
| 1 | top row, from the top-left corner | C 36 · E 40 · G 43 · A 45 |
| 2 | right side, from the top-right corner down | F 41 · A 45 · C 48 · D 50 |
| 3 | bottom row, from the bottom-right corner left | G 43 · B 47 · D 50 · B 47 |
| 4 | left side, from the bottom-left corner up | C 48 · G 43 · E 40 · C 36 |

> **Check:** MIDI note 36 is called C2 in some apps and C1 in others. Press **H** to show note names on the Points, and listen: if the bass is too low or high, move all Points by 12.

## 1. Place the 16 Points

Start from a clean project (see *Start a clean project*), with grid snapping on (**N** toggles it).

1. Press **W** (Place Tool) and **1** (Note Points).
2. Click 16 grid squares around a 5 × 5 square: the outline only, with the middle empty. The **first Point you place is the Starting Point**. Make it the top-left corner, the first C.

## 2. Link them in order

1. Press **E** (Path Tool).
2. Drag from each Point to the next, going around clockwise: top left → top right → down the right side → bottom right to left → up the left side.
3. Finish with a Path from the last Point back to the first.

Every Path is one square, so every note lasts one beat.

## 3. Set each note

1. Press **Q** (Select Tool) and click a Point. The **Point Properties** pane opens on the right.
2. Set **Note** to the number from the table, and **Channel** to the synth's MIDI channel, for example **1**.
3. Set **Duration** to **0.5** (half a beat), so the bass bounces.
4. Repeat for all 16.

**Faster:** set one Point's Channel and Duration, copy its properties (**C**), select the rest, and paste (**V**). Then change only the notes. **+ / −** on the number row nudges a selected Point's note by 1; hold **Shift** for 5, **Ctrl + Shift** for 12.

## 4. Send it to the synth

**Midinous Port** is a virtual MIDI port: Bitwig sees it directly, but hardware needs a route.

```routing
midinous-to-monologue
```

1. Connect the monologue to the computer by USB.
2. List the ports, then connect Midinous to the synth, using the exact names shown:

   ```bash
   aconnect -l
   aconnect "Midinous Port" "monologue"
   ```

   > **Check:** the names above are examples. Copy them from `aconnect -l`.

3. Press **Space** to play. Watch the **Traveler** (the moving dot) go around the square once every 4 bars.

## Optional: sync the drums

1. In the **Toolbox**, turn on **Send Clock** (24 ppqn). Midinous sends clock and start/stop on **Midinous Clock Port**.
2. Route it to the drum machine with `aconnect "Midinous Clock Port" "Elektron Digitakt"`, and set the Digitakt to receive clock.

## Make it generative

This is where Midinous goes beyond a step sequencer:

- Select a Point and set **Probability** to 70: that note sometimes drops out.
- Press **.** to change a corner Point's mode to **Random**, and add a second Path from it. Now the line sometimes takes a detour.

---

*Source: Midinous User Manual 1.2.1.0. Pages 14, 16, 21, 23–25, 29–30, 32, 40–41.*
