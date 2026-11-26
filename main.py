#!/usr/bin/env python3
"""Rejected Olympic Sports — make.fun entry.

Writes one funny single-line sport the Olympics turned down to
``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (default ``/output``).

The line is a single UTF-8 text of 1-200 characters, not only
whitespace, exactly as the competition gate requires.
"""

import os
import sys

ENTRY = (
    "Synchronised Apologising: two athletes say sorry at the same time "
    "for the same thing, judged on sincerity, timing, and who means it less."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    """Return an error message if *text* fails the gate, else None."""
    if not isinstance(text, str):
        return "entry is not text"
    if not text.strip():
        return "entry is only whitespace"
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        return "entry must be %d-%d characters, got %d" % (
            MIN_CHARS,
            MAX_CHARS,
            len(text),
        )
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    return None


def main():
    error = validate(ENTRY)
    if error is not None:
        print("invalid entry: %s" % error, file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)

    # Read back what was written: the gate reads the file, not our
    # in-memory string, so a write/encoding failure must fail here.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != ENTRY:
        print("invalid entry: written file differs from entry", file=sys.stderr)
        return 1
    if validate(written) is not None:
        print("invalid entry: written file fails the gate", file=sys.stderr)
        return 1

    print("wrote %s (%d characters)" % (path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
