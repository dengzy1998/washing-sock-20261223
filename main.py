#!/usr/bin/env python3
"""Entry for make.fun bounty: The Funniest One-Line Excuse Your Washing
Machine Gave for Eating One Sock.

Writes the one-line excuse (132 characters, gate is 1-160) to
$MAKEFUN_OUTPUT_DIR/entry.txt and nowhere else. No title, no surrounding
quotation marks, no explanation after the line, per the bounty rules.
"""
import os
from pathlib import Path

LINE = (
    "You overload me every Sunday, skip my overtime, then act surprised "
    "at 13 socks; the fourteenth was my wages, and it's in the filter."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
