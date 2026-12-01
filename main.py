#!/usr/bin/env python3
"""Placard from 3026: one deadpan museum wall card for a 2026 household object.

Writes a single sentence (1-280 chars) to /output/entry.txt.
"""
import os

ENTRY = (
    # One sentence, 256 characters: a 3026 wall card for a 2026 TV remote.
    "Television Remote Control, 2026: a flat black wand bearing forty-seven "
    "buttons, of which its owner pressed three, employed nightly from the sofa "
    "to command a distant glowing rectangle, and blamed, along with its "
    "batteries, whenever the rectangle disobeyed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
