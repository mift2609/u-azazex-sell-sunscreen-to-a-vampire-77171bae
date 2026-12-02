#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes a single line selling sunscreen to a vampire to /output/entry.txt.
"""

import os

ENTRY = (
    "SPF 5000: the sunscreen that lets a vampire do the 8am school run "
    "and come home as a parent, not a dustpan."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
