#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Writes one line (at most 199 characters) to /output/entry.txt: a
Yelp-style review of living with its owner, from the dog's point of
view. Python 3.13 standard library only; no network access.

The line is validated before anything is written, so a line that
breaks the competition's limit fails loudly instead of silently
submitting an invalid entry.
"""

import os

MAX_CHARS = 199

LINE = (
    "\u2605\u2605\u2605\u2605\u2605 New human moved in: she smells like lavender, "
    "feeds me from her plate, and he has never been happier. "
    "I have filed to keep her. He can stay too, on probation."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the rules."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )
    if not line.strip():
        raise ValueError("entry must not be blank")
    return line


def main() -> None:
    line = validate(LINE)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # The grader reads the output as another user: the file must be
    # world-readable. Only the file's mode is touched, never the
    # output directory's.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
