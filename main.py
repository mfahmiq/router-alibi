#!/usr/bin/env python3
"""The Router's Alibi — make.fun bounty entry.

Writes the champion one-liner to /output/entry.txt (and to entry.txt
when run locally). Deterministic: the same bytes on every run.
"""

import os

ENTRY = "I was updating my firmware. Yes, during your job interview. No, I don't see the problem."


def validate_entry(text: str) -> str:
    """Validate the entry before it is written.

    The bounty requires a single one-liner: 1-140 characters, exactly
    one line, valid UTF-8. Returns the normalised payload (entry +
    trailing newline) so the writer never has to guess the format.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text:
        raise ValueError("entry must not be empty")
    if len(text) > 140:
        raise ValueError(f"entry is {len(text)} chars, over the 140-char limit")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    text.encode("utf-8")  # raises UnicodeEncodeError on invalid content
    return text + "\n"


def write_entry(path: str, payload: str) -> None:
    """Write the validated payload to ``path`` as UTF-8."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(payload)


def main() -> None:
    payload = validate_entry(ENTRY)
    out_dir = "/output"
    if os.path.isdir(out_dir):
        write_entry(os.path.join(out_dir, "entry.txt"), payload)
    write_entry(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), payload)
    # Read-back verification: the file on disk must be byte-identical
    # to what validation produced, otherwise the entry is not trusted.
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "r", encoding="utf-8") as f:
        written = f.read()
    if written != payload:
        raise SystemExit(
            f"verification failed: entry.txt does not match ENTRY "
            f"(wrote {len(written)} chars, expected {len(payload)})"
        )


if __name__ == "__main__":
    main()
