"""CLI `agoralar-ui`: показать путь к статике или скопировать её."""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

from agoralar_ui import __version__, path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="agoralar-ui",
        description="Отдельный интерфейс AgoraLar (статика поверх API v1)",
    )
    parser.add_argument("--version", action="version", version=f"agoralar-ui {__version__}")
    parser.add_argument(
        "command",
        nargs="?",
        choices=("path",),
        help="path — напечатать каталог статики (поведение по умолчанию)",
    )
    parser.add_argument(
        "--copy",
        metavar="DIR",
        type=Path,
        help="скопировать UI в DIR (например, в dist/) и напечатать путь",
    )
    args = parser.parse_args(argv)

    source = path()
    if args.copy is None:
        print(source)
        return 0

    target = args.copy
    target.mkdir(parents=True, exist_ok=True)
    shutil.copytree(
        source, target, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__")
    )
    print(target)
    return 0


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
