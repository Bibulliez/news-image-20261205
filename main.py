#!/usr/bin/env python3
"""make.fun entry v5: "Sum up 5 December's world news in one image".

Writes the pre-built summary image to /output/entry.png.
Deterministic: it copies the bundled entry.png byte-for-byte, so two runs
produce identical output. No network access, no randomness.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main() -> int:
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    return 0


if __name__ == "__main__":
    sys.exit(main())
