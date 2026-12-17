# Find a clear bank

The Octatrack MKII stores your work like this:

- A **set** lives on the Compact Flash card and holds **projects** plus one shared **audio pool** of samples.
- A **project** has **16 banks (A–P)**.
- Each bank has **16 patterns** and **4 parts**:
  - A **pattern** is the sequence: trigs and locks.
  - A **part** is the sound: machines, samples, effects and scenes.

A clear bank has no patterns in use, and its parts don't point at samples you care about.

> The Octatrack saves changes to the card automatically as you work, so there's no save step to remember. **SAVE** (**[FUNC] + [PROJ]**) marks a state you can **RELOAD** later.

## How to read the TRIG keys

| Key | After **[BANK]** | After choosing a bank |
|---|---|---|
| **Unlit** | Empty bank | Empty pattern |
| **Green** | Bank with content | Pattern with content |
| **Red** | The active bank | The active pattern |

## Option 1: look for an empty bank

1. Press **[BANK]**. The screen says **CHOOSE BANK**.
2. Look for an **unlit** key among **[TRIG 1–16]**. TRIG 1 is bank A and TRIG 16 is bank P.
3. Press it. The screen says **CHOOSE PATTERN**. Press **[TRIG 1]** for its first pattern.

You must choose within four seconds. **[NO]** backs out.

## Option 2: clear patterns yourself

Do this for each pattern in the bank:

1. Make sure you're **not** in GRID RECORDING mode. The RECORD key must be unlit.
2. Select the pattern with **[PTN] + [TRIG n]**.
3. Press **[FUNC] + [PLAY]**. The screen shows **CLEAR PATTERN**.

This removes all trigs from all 16 tracks, but leaves the **part** (machines and samples) as it was. To undo, press **[FUNC] + [PLAY]** again straight away (**UNDO PATTERN**).

## Option 3: start an empty project

This gives you all 16 banks empty, with the same sample library.

1. Press **[PROJ]**, select **PROJECT**, then **CHANGE** in the PROJECT section.
2. Choose **<CREATE EMPTY PROJECT>** and press **[YES]**. Name it and press **[YES]**.

The current project is synced to the card before the new one loads, so nothing is lost.

> **Before removing the CF card**, choose **[PROJ] → PROJECT → SYNC TO CARD**. Pulling the card without syncing can lose data.

---

*Source: Elektron Octatrack MKII User Manual, OS 1.40C. Sections 4.1–4.12, 8.2, 8.4.1, 10.1, 12.2.1 and 12.9.2.*
