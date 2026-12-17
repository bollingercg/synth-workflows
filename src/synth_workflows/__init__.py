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
