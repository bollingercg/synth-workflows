# synth-workflows

Step-by-step workflows for my synths, samplers, drum machines and MIDI gear.
The same Markdown files feed two front ends:

- **Computer:** a Textual terminal app. `uv run synth-workflows`
- **iPad:** a static site, built by `uv run synth-workflows-site` into `site/` and
  deployed to GitHub Pages on every push to `main`. It works offline once visited,
  and can be added to the Home Screen.

## One step at a time

Press **s** on a workflow to see it one step at a time, full screen. For a small
wall display, `uv run synth-workflows --wall` starts with a full-screen device list
and opens every workflow this way. Text size is the terminal's font size: 50 columns
by 14 rows is large type on a 7-inch screen read from 2 feet. No mouse is needed:

| Key | Does |
|---|---|
| Space or → | Next step (scrolls first if there is more to read) |
| Backspace or ← | Previous step |
| d, w, p | Drum grid, wiring or parts table; the same key returns to your step |
| o | List the links on this page, to follow one |
| b | Play the ska beat on the Digitakt, on pages that show it; b again stops it |
| Esc | Back to the list |

In the normal layout, **o** also lists the page's links and Backspace returns to the
previous page.

## Playing a beat on the Digitakt

On any page with the ska groove, press **b**. The app plays the kick, snare and hi-hat
on tracks 1, 2 and 3 over USB, using whatever sounds are loaded there, until you press
**b** again (or for ten minutes). It sends only notes, so it changes nothing on the
Digitakt as long as the Digitakt isn't in LIVE RECORDING mode. The settings it needs are
in *Connect to the computer by USB*.

It needs Linux with `aplaymidi` (package `alsa-utils`). A groove can be played when its
file has a `[play]` table and that device's `instrument.toml` has a `[midi]` table.

## Adding or hiding an instrument

Each instrument is a folder under `instruments/`:

```
instruments/digitakt/
  instrument.toml      # name, maker, order, enabled
  01-clear-bank.md     # one Markdown file per workflow; the number sets the order
  02-ska-4-bar.md
```

Set `enabled = false` in `instrument.toml` to hide an instrument everywhere
without deleting it. A workflow's title is its first `# ` heading.

Facts in each workflow come from the maker's manual, cited at the bottom.
Anything the manual does not confirm is marked **Check:**.
Facts confirmed on the device itself (MIDI captures, USB audio tests, project
files) and how to find them for a new device are in
[docs/discovering-device-settings.md](docs/discovering-device-settings.md).

## Table layout

`table.toml` holds one or more layouts of the table (the current one, and one with the Airwave),
each listing the devices row by row from the back. Both front ends draw them as
ASCII maps on the *Table layout* page; in the TUI, press **l** to see it full
screen, then **p** for the larger map with each device's ports and what they
connect to. Devices in no layout are listed as not placed yet, unless they are under
`off_table`.

The port map (*Table ports and connections*) combines each device's `ports`, from
its `instrument.toml`, with the `routings` a layout names. A device's port names
must match the ones its routings use.

## reMarkable PDF

```bash
uv run synth-workflows-pdf                    # Sound System watermark
uv run synth-workflows-pdf --theme two-tone   # any theme slug from themes.toml
```

Pages match the Paper Pro screen (1620 × 2160 px). The text is always black on
white; the theme only adds a faint watermark. The contents page and the
"‹ Contents" link on every page are tappable internal links, and the PDF's
bookmarks list every instrument and workflow. The iPad site also links the
latest PDF. Copy it to the tablet with the reMarkable desktop app or the USB
web interface.

## Themes

Ten themes live in `src/synth_workflows/themes.toml`; both front ends are generated
from it. Sound System is the default. In the TUI press **t** to cycle (or Ctrl+P →
theme); the choice is saved in `~/.config/synth-workflows/settings.toml`. On the iPad,
use the picker on the home page; Safari remembers it.

Add a theme by adding a table to `themes.toml`: colours, `font`, `motif` (the band
across the top of web pages) and `boxy` for heavy square borders.

## Develop

```bash
uv run pytest                 # tests
uv run synth-workflows-site   # build the site
python -m http.server -d site # preview it at http://localhost:8000
```
