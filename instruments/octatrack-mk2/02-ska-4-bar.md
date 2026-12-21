# Make a 4-bar ska song

This is the same 4-bar, 140 BPM ska loop as the other instruments. The Octatrack plays **samples**, so each part is a sample on its own track, and the chords move by changing **pitch** per step.

| Track | Part | Steps in each bar (16 steps) |
|---|---|---|
| 1 | Kick | the grid below |
| 2 | Snare | the grid below |
| 3 | Hi-hat | the grid below |
| 4 | Bass (a single bass note) | 1, 5, 9, 13 |
| 5 | Skank (a single chord stab) | 3, 7, 11, 15 |

**The beat** (16 steps, one bar; see also *Drum grooves*):

```groove
ska
```

The chords are **I – IV – V – I**, one per bar.

## Before you start

1. Load an empty bank or project. See *Find a clear bank*.
2. Mount a set with samples in its audio pool. The **PRESETS** set on the CF card that ships with the Octatrack has a full audio pool.

> **Check:** the manual doesn't list the PRESETS sample folders. Look for a kick, snare, hi-hat, a bass note and an organ or piano **chord stab**.

## 1. Tempo and length

1. Press **[TEMPO]** and turn **LEVEL** to **140**. **[UP]/[DOWN]** change the decimals.
2. Press **[FUNC] + [PAGE]** to open SCALE SETUP. Leave **PATTERN SCALE** at 16 steps for now.
3. Optional metronome: **[CUE] + [TEMPO]** toggles it on and off.

## 2. A Flex machine and a sample on tracks 1–5

For each track:

1. Press **[TRACK n]**.
2. Press **[FUNC] + [SRC]** to open SRC SETUP. Press **[LEFT]** for the machine list, choose **FLEX**, and press **[YES]**.
3. Press **[RIGHT]** for the sample slot list.
4. Pick an empty slot and press **[YES]**. This opens the audio pool. Choose the sample and press **[YES]**.

## 3. Program bar 1 (grid recording)

1. Press **[RECORD]**. It lights red: you're in GRID RECORDING mode.
2. For each track, press **[TRACK n]** and tap the steps from the table.
3. Press **[PLAY]** to hear it. **[TRIG] + [YES]** previews a single step.

## 4. Stretch to 4 bars

1. Press **[FUNC] + [PAGE]** and set **PATTERN SCALE** to **64** steps. Pressing **[PAGE]** in this menu steps through the total length.
2. The manual says the trigs are copied onto the new pages automatically, unless that's turned off in PERSONALIZE.

## 5. Change the chords in bars 2–4

Stay in GRID RECORDING mode. Press **[PAGE]** to move between the four pages, one bar each.

1. Press **[TRACK 4]** (bass), then **[SRC]**.
2. **Page 2:** hold the bass trigs and turn **knob A** (**PTCH**) to **+5**: the IV.
3. **Page 3:** do the same with **+7**: the V.
4. Leave page 4 at **0**.
5. Repeat for **[TRACK 5]** (skank). Holding a trig and turning a knob sets a **parameter lock** on that step, and a flashing TRIG key shows it.

## 6. Keep it

- The Octatrack saves to the card automatically.
- To mark this version, press **[FUNC] + [PROJ]**, a quick SAVE.
- To keep this part's sounds, save the part: press **[PART]**, then **[FUNC] + [PART] → SAVE**. Then **[FUNC] + [CUE]** can reload it after tweaking.

## Optional: play the bass on the monologue

The Octatrack's eight **MIDI tracks** make no sound: they send notes out of **MIDI OUT**. Here MIDI track 1 plays the bassline on the monologue instead of the bass sample, and the Octatrack leads the tempo: it sends MIDI clock and start/stop, so anything set to follow external clock keeps time with it. This assumes the 64-step pattern from step 4.

```routing
octatrack-mk2-to-monologue
```

1. Run a MIDI cable from the Octatrack's **MIDI OUT** to the monologue's **MIDI IN**. The Octatrack's USB port only transfers files, so MIDI needs the cable.
2. Set the monologue's MIDI channel to **1** (GLOBAL EDIT mode, GLOBAL 4 → MIDI Ch).
3. Press **[MIDI]**. It lights up, and the [TRACK] keys now select the MIDI tracks.
4. Press **[FUNC] + [MIDI]** to open MIDI SYNC. Turn on **CLOCK SEND** and **TRANSPORT SEND** with **[YES]**.
5. Press **[TRACK 1]**, then double-press **[SRC]** to open NOTE SETUP. Set **CHAN** to **1** and press **[YES]** to make it take effect.
6. In GRID RECORDING mode, on each of the four pages, tap steps **1, 5, 9 and 13**. Hold them and turn knob **A** (**NOTE**) to that bar's root: **C, F, G, C**.
7. Press **[MIDI]** again to return to the audio tracks, and mute the bass sample with **[FUNC] + [TRACK 4]**.

> **Check:** the manual doesn't say which octave suits the monologue. Start around C2 and move NOTE up or down by ear.

## Optional: hear the Digitakt and Digitone through it

In the DIN rig, the other machines' audio runs through the Octatrack, so one pair of outputs carries the whole band.

```routing
din-rig-audio
```

1. Connect the Digitakt's main outputs (L/R) to the Octatrack's inputs **A/B**, and the Digitone's to **C/D**.
2. Press **[MIX]** to open the MIXER menu. Turn up **AB DIR** (Digitakt) and **CD DIR** (Digitone) with the LEVEL knob: **127** passes each pair to the main outputs at its own level, **0** mutes it.
3. Use **AB GAIN** and **CD GAIN** in the same menu if one machine is too loud or too quiet.
4. Connect the Octatrack's **MAIN OUT** (L/R) to the inputs of the Scarlett audio interface. The whole band then plays through the monitor speakers on the Scarlett's outputs, and reaches the computer over the Scarlett's USB cable, ready to record in Bitwig.

DIR audio skips the Octatrack's track effects. To put a delay or filter on the Digitakt or Digitone, play the input through a **Thru machine** on a spare track instead (manual 16.1.2).

## Optional: play it live instead

1. Press **[FUNC] + [UP]/[DOWN]** to choose the **CHROMATIC** trig mode. The TRIG keys become a two-octave keyboard, with the sample's root on **[TRIG 13]**.
2. Hold **[RECORD]** and press **[PLAY]** to live-record. Live recording is quantized to whole steps by default.
3. In the default **TRACKS** trig mode, **[TRIG 9–16]** play tracks 1–8. That works well for recording drums live.

---

*Source: Elektron Octatrack MKII User Manual, OS 1.40C. Sections 3.1, 3.2, 4.4, 6.1.4–6.3.2, 8.4.1, 8.5.1, 8.6.6, 8.7.2, 8.9, 10.2.2, 10.2.3, 11.5, 12.3, 12.5, 12.7.1, 12.7.2, 12.15, 15.1, 15.4.1–15.4.2, 8.8 and 16.1.2.*
