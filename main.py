#!/usr/bin/env python3
"""The Router's Alibi — make.fun bounty entry.

Writes the champion one-liner to entry.txt inside the output
directory given by MAKEFUN_OUTPUT_DIR (default "/output").
Deterministic: the same bytes on every run, no network, no clock,
no randomness, Python 3.13 standard library only.
"""

import os

ENTRY = "I was updating my firmware. Yes, during your job interview. No, I don't see the problem."


def resolve_output_dir() -> str:
    """Return the directory entry.txt must be written to.

    The grader sets MAKEFUN_OUTPUT_DIR; when it is absent (local
    runs) the default is "/output". The script never writes next to
    itself, because the grader's directory is read-only.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def validate_entry(text: str) -> str:
    """Validate the entry and return the payload to write.

    The bounty requires a single one-liner: 1-140 characters, exactly
    one line, valid UTF-8. The returned payload is the entry plus one
    trailing newline.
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


def verify_written(path: str, payload: str) -> None:
    """Read the file back and confirm it is byte-identical to ``payload``.

    The file on disk must match exactly what validation produced,
    otherwise the entry is not trusted.
    """
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != payload:
        raise SystemExit(
            f"verification failed: entry.txt does not match ENTRY "
            f"(wrote {len(written)} chars, expected {len(payload)})"
        )


def main() -> None:
    payload = validate_entry(ENTRY)
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    write_entry(target, payload)
    verify_written(target, payload)


if __name__ == "__main__":
    main()
