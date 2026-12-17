# Start a clean project

Midinous is a **non-linear MIDI sequencer**: there's no timeline. You place **Points** on a grid and link them with **Paths**. **Distance is time**: by default, one grid square is a **quarter note**. It makes no real sound itself. It sends MIDI out of a virtual port named **Midinous Port**, to Bitwig or to hardware.

It's installed through Steam on this machine, and runs natively on Linux.

## 1. New document

1. Start Midinous from the app launcher or Steam.
2. Press **Esc** to open the Main Menu, then choose **New**. Or press **Ctrl + N**.
   - If the current document has unsaved changes, Midinous asks first. Loading can't be undone.

## 2. Set tempo, key and grid

The **Performance controls** run along the top of the window.

1. **Tempo:** type **140**, or tap the tap button in time.
2. **Root / Scale:** leave **C** and **Chromatic** for now. They only change Points that use *Force Scale* or relative values.
3. **Grid rule** and **beat division:** leave the defaults, so one grid square is one beat.

**To make these the default for every new document:** Main Menu → **Options → On Startup**. Set Tempo, Root, Scale, Grid Size and Beat Division there.

## 3. Pick the sound for a quick listen

- **Internal Synth:** in the **Toolbox**, turn on the Internal Synth button, or press **M**. It plays simple waveforms, chosen per MIDI channel in **Options → General → Waveforms Per Channel**.
- **Real instruments:** leave it off and route **Midinous Port**. See *Build the 4-bar ska bass*.

## 4. Save it

1. Main Menu → **Save As**, and type a name. Afterward, **Ctrl + S** quick-saves.
2. Files live in `~/.local/share/Midinous` (Main Menu → **Local Files** opens it).

**Safety nets:**
- **Autosave:** every 5 minutes, keeping the last hour (12 files), under **Open → Autosaves**.
- **MIDI files:** every time you press Play, Midinous records what it sends to a `.mid` file in Local Files, keeping the last 5 plays.

---

*Source: Midinous User Manual 1.2.1.0 (installed with the app as `Manual.pdf`). Pages 1–2, 12–14, 37–39.*
