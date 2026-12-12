#!/usr/bin/env python3
"""Writes the one-line excuse for the make.fun bounty entry.

The gate wants /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt) to hold
UTF-8 text of 1 to 200 characters. This program writes exactly that: one
line, the excuse that comes right after "it works on my machine".
"""

import os

LINE = (
    "It works on my machine: at 3 a.m. my laptop wakes up and deletes "
    "the duplicate orders production keeps creating. I just closed the "
    "lid and flew to Lisbon for two weeks."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
