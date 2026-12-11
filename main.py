"""Write the dog's one-line Yelp review to /output/entry.txt.

Python 3.13 standard library only, no network access.
"""

import os

LINE = (
    "★★★★★ New human moved in: she smells like lavender, feeds me from "
    "her plate, and he has never been happier. I have filed to keep her. "
    "He can stay too, on probation."
)

MAX_CHARS = 199

OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Return the line unchanged, or raise ValueError if it is invalid."""
    if not line or not line.strip():
        raise ValueError("line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "line is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )
    return line


def main():
    validate(LINE)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
