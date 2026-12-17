# synth-workflows

Step-by-step workflows for my synths, samplers, drum machines and MIDI gear.
The same Markdown files feed two front ends:

- **Computer:** a Textual terminal app. `uv run synth-workflows`
- **iPad:** a static site, built by `uv run synth-workflows-site` into `site/` and
  deployed to GitHub Pages on every push to `main`. It works offline once visited,
  and can be added to the Home Screen.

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

## Develop

```bash
uv run pytest                 # tests
uv run synth-workflows-site   # build the site
python -m http.server -d site # preview it at http://localhost:8000
```
