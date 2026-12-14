#!/usr/bin/env python3
"""Loaf Achieved entry: write the entry picture to /output/entry.png.

The picture ships in this repository as entry.jpg (1024x1024 JPEG).
This program copies its bytes deterministically, so every run produces
a byte-identical /output/entry.png.
"""

import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    target = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"

    with open(source, "rb") as f:
        data = f.read()

    parent = os.path.dirname(os.path.abspath(target))
    os.makedirs(parent, exist_ok=True)
    with open(target, "wb") as f:
        f.write(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
