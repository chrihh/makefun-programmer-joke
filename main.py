#!/usr/bin/env python3
"""The Base Case — a one-line entry for the make.fun bounty
u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

# The whole entry: a conditional with no base case, taken literally.
LINE = "My wife sent me for a loaf of bread — 'if they have eggs, get a dozen.' I came home with twelve loaves. She never specified the base case."


def entry_path() -> str:
    """Where the scorer reads the entry from."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    with open(entry_path(), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
