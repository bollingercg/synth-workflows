# Connect as a MIDI controller

The ROLI **Airwave** is a camera tower that watches your hands above the keys and turns their movement into MIDI. On this Linux machine, ROLI's software is replaced by the **airwave** program in `~/git/airwave`. It sends six gestures as **MIDI CC** (control change: a knob-like value from 0 to 127) on **channel 1**, on a virtual port named **Airwave Expression**.

| Gesture | What your hand does | CC (left / right) |
|---|---|---|
| **Raise** | Lift the hand above the keys | 26 / 27 |
| **Glide** | Move along the keys from where the hand appeared | 24 / 25 |
| **Slide** | Move toward or away from you | 22 / 23 |
| **Grasp** | Close the hands (one fist 64, two fists 127) | 21 (both hands) |

## 1. Start the driver

1. Make sure ROLI's or Ultraleap's tracking service isn't running. It would take the camera.
2. Plug the Airwave into USB.
3. Keep your hands out of view, and run:

   ```bash
   cd ~/git/airwave && uv run python -m airwave --verbose
   ```

   It uses the first second, with no hands in view, to find the keyboard.
4. Move a hand over the keys. `--verbose` prints each CC as it's sent.

## 2. Check the port

```bash
aconnect -l
```

Look for a client named **Airwave** with a port **Airwave Expression**. Bitwig and `aconnect` both see it like any other MIDI controller.

## 3. Add it to Bitwig

1. **Settings → Controllers → Add controller → Generic → MIDI Keyboard**, with **Airwave Expression** as the input.
2. Map one gesture at a time. Restart the driver sending only that gesture, so MIDI learn can't catch the wrong one:

   ```bash
   uv run python -m airwave --gestures raise
   ```

3. In Bitwig, right-click a knob, choose MIDI learn (**Learn Controller Assignment…**), and move your hand.

> **Check:** the exact Bitwig menu names may differ in your version. Look for "learn" in the knob's right-click menu.

**If the Airwave drops off USB,** every CC resets to its rest value and the driver reconnects by itself. The MIDI port stays open, so Bitwig keeps its mappings.

---

*Source: the airwave project README and GLOSSARY (`~/git/airwave`).*
