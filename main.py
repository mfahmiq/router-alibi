#!/usr/bin/env python3
"""The Router's Alibi — make.fun bounty entry.

Writes the champion one-liner to /output/entry.txt (and to entry.txt
when run locally). Deterministic: the same bytes on every run.
"""

import os

ENTRY = "I was updating my firmware. Yes, during your job interview. No, I don't see the problem."


def main() -> None:
    text = ENTRY + "\n"
    out_dir = "/output"
    if os.path.isdir(out_dir):
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
