#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late — entry program.

Writes a single-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python standard library only. The excuse is deliberately not the usual
traffic / alarm / cat route: a GPS detour with an edible souvenir.
"""

import os

ENTRY = (
    "I was on time, but my GPS rerouted me through a farmers' market "
    "and I came back with jam and no regrets."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
