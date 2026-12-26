"""`fontes` command. Fargate tasks start here with a job name and arguments."""

from __future__ import annotations

import argparse

from fontes import __version__
from fontes.plugins import GROUPS, available


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="fontes")
    parser.add_argument("--version", action="version", version=__version__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("plugins", help="List installed plugins")

    args = parser.parse_args(argv)
    if args.command == "plugins":
        for kind in GROUPS:
            print(f"{kind}: {', '.join(available(kind)) or '-'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
