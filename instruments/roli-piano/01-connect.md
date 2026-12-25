# Connect as a MIDI controller

The ROLI Piano (49 keys) has **no sounds of its own**. Every key press goes out as MIDI to something that makes sound: a computer, an iPad, or a hardware synth. So the ROLI Piano's clean slate is a working connection, not a cleared bank.

| Way to connect | Best for |
|---|---|
| **USB-C** | The computer (Bitwig, ROLI Studio). Lowest latency, and it charges the battery. |
| **Bluetooth MIDI** | The iPad and ROLI Learn. The keys pulse **blue** at power-on while it waits to pair. |
| **MIDI Out** port | A hardware synth such as the minilogue or Digitakt, with no computer at all. |

## 1. Power and battery

1. Press the **Power/Mode** button. Its colour shows the charge: **red** below 20%, **yellow** 20–88%, **green** above 88%.
2. Charge it with the included USB-C cable and 30 W charger.

## 2. Pick a MIDI mode

The ROLI Piano can send **MPE**: each note on its own MIDI channel, so each note can bend and swell on its own. Hardware synths like the Digitakt and the Korgs expect **plain MIDI on one channel**.

- When it's a MIDI controller, the **Power/Mode** button switches between MIDI modes.
- For hardware synths, choose the non-MPE (single-channel) mode.

> **Check:** ROLI's public pages don't list the mode names, their LED colours or the channel the single-channel mode uses. **ROLI Dashboard** (the settings app) shows and sets them. Write them here once you've seen them.

## 3a. To the computer (Linux)

1. Plug in USB-C.
2. In a terminal, list the MIDI ports:

   ```bash
   aconnect -l
   ```

   The piano appears as a client with a name like *ROLI Piano*.
3. In Bitwig: **Settings → Controllers → Add controller → Generic → MIDI Keyboard**, and choose the piano's port.

## 3b. Straight to a hardware synth

1. Connect the piano's **MIDI Out** to the synth's **MIDI In**.
2. Set the synth to listen on the piano's channel.

> **Check:** the MIDI Out port is reported as a 3.5 mm TRS jack (synthanatomy.com), so you need an adapter to the synth's 5-pin DIN socket. Whether it is TRS type A or B isn't confirmed.

## Factory reset

Hold **Power/Mode** and **both octave buttons** for three seconds.

---

*Source: ROLI Piano FAQs, roli.com (the full manual on support.roli.com needs a ROLI login).*
