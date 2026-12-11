"""A dog's one-line Yelp review of living with its human.

Writes the review, followed by one newline, to /output/entry.txt.
Python 3.13 standard library only. No network, no input, no randomness:
every run writes the same bytes.
"""

import os

LINE = (
    "\u2605\u2605\u2605\u2605\u2605 New human moved in: she smells like lavender, "
    "feeds me from her plate, and he has never been happier. "
    "I have filed to keep her. He can stay too, on probation."
)

MAX_CHARS = 199

OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Return line as it is when it is a usable entry, else raise ValueError."""
    if not isinstance(line, str):
        raise ValueError("the entry must be text")
    if not line.strip():
        raise ValueError("the entry is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("the entry must be one line")
    if line != line.strip():
        # A stray space at either end would be judged as part of the line.
        raise ValueError("the entry has a space at its start or end")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "the entry is %d characters; the limit is %d" % (len(line), MAX_CHARS)
        )
    return line


def main():
    text = validate(LINE) + "\n"
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # The grader reads the file as another user: make the file readable.
    # Only the file is touched; the output folder is not ours to change.
    try:
        os.chmod(OUTPUT_PATH, 0o644)
    except PermissionError:
        # The file was there before this run and belongs to someone else.
        # The line is written; a mode we may not set must not fail the run.
        pass


if __name__ == "__main__":
    main()
