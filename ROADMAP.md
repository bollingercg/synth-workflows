# Roadmap

What may come next for this project. An item is either:

- **Planned:** agreed, and waiting on something named below.
- **Potential:** worth remembering, but nobody has decided to build it.

## Planned

### Airwave on the table

Add the ROLI Airwave to the table as a MIDI controller.

- **Waiting on:** Christopher sorting out the hardware for it.
- **Already here:** the Airwave workflows, and the layout *Roadmap: with the Airwave* in `table.toml`.
- **To check:** whether it can see your hands from behind the Octatrack.

## Potential

### Test sound for each Elektron device

From the wall display, send one test note to each Elektron device to find out where a sound problem is. The Digitakt and Digitone play through the Octatrack, so the result narrows it down:

| What you hear | Where to look |
|---|---|
| Both play | The audio path works from end to end |
| Only one plays | The silent device: its audio cable, volume, MIDI settings or USB connection |
| Neither plays | The shared part, from the Octatrack's mixer onward |

- **Digitakt and Digitone:** a USB cable from the Raspberry Pi to each one carries the note. The Digitakt also needs a sample on the track being tested.
- **Octatrack:** its USB port is storage only, so it needs a USB-to-MIDI interface into its MIDI IN. The KeyStep is thought to use that input now.
- **USB ports:** a Raspberry Pi 2 has four. The two devices, a keyboard and a Wi-Fi adapter would fill them, so a powered hub may be needed.
- **What it can't test:** the 5-pin MIDI cables that carry the Octatrack's clock, because the note travels over USB. For those, press play on the Octatrack and see whether the others start.
- **Depends on:** the key that plays the ska beat on the Digitakt ([PR 40](https://github.com/bollingercg/synth-workflows/pull/40)) working on the real device.
