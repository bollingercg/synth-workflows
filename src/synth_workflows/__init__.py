import argparse
from pathlib import Path

from synth_workflows.catalog import default_root


def _root_from_args() -> Path:
    parser = argparse.ArgumentParser()
    parser.add_argument("--instruments", type=Path, default=None, help="instruments folder")
    return parser.parse_args().instruments or default_root()


def main() -> None:
    """Run the terminal app."""
    from synth_workflows.app import WorkflowsApp

    WorkflowsApp(_root_from_args()).run()


def build_site() -> None:
    """Build the static iPad site into ./site."""
    from synth_workflows.site import build

    out = build(_root_from_args(), Path("site"))
    print(f"Site written to {out}")


def build_pdf() -> None:
    """Build the reMarkable Paper Pro PDF."""
    from synth_workflows.pdf import build_pdf as _build
    from synth_workflows.themes import DEFAULT_THEME

    parser = argparse.ArgumentParser(description="Build the reMarkable PDF.")
    parser.add_argument("--instruments", type=Path, default=None, help="instruments folder")
    parser.add_argument("--theme", default=DEFAULT_THEME, help="watermark motif, e.g. two-tone")
    parser.add_argument("--out", type=Path, default=Path("synth-workflows.pdf"))
    args = parser.parse_args()
    out = _build(args.instruments or default_root(), args.out, theme=args.theme)
    print(f"PDF written to {out}")
