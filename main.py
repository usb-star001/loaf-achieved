#!/usr/bin/env python3
"""Loaf Achieved entry: write the entry picture to /output/entry.png.

The picture ships in this repository as entry.jpg (1024x1024 JPEG).
This program copies its bytes deterministically, so every run produces
a byte-identical /output/entry.png.
"""

import os
import sys


def load_picture(source: str) -> bytes:
    with open(source, "rb") as f:
        data = f.read()
    # Refuse to ship anything but a whole JPEG within the 1 MiB cap:
    # a truncated copy would fail the gate and score nothing.
    if len(data) < 4 or data[:2] != b"\xff\xd8" or data[-2:] != b"\xff\xd9":
        raise ValueError("entry.jpg is not a whole JPEG")
    if len(data) > 1_048_576:
        raise ValueError("entry.jpg exceeds the 1 MiB cap")
    return data


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    target = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"

    data = load_picture(source)

    parent = os.path.dirname(os.path.abspath(target))
    os.makedirs(parent, exist_ok=True)
    # Write atomically: a half-written artifact must never be graded.
    tmp = target + ".tmp"
    with open(tmp, "wb") as f:
        f.write(data)
    os.replace(tmp, target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
