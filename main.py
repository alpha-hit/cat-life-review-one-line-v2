#!/usr/bin/env python3
"""A cat reviews its human's life, as a film critic would a sequel.

The program assembles the review from three beats (the premise, the
recurring plot, the twist), checks it is exactly one line of 25-45
words, and writes it to entry.txt. Standard library only, no input,
no network: the same line every run.
"""

import os
from pathlib import Path

# Three beats of the review, joined into a single line.
BEATS = [
    "I have watched the sequel to your life for nine years",
    "the plot is still you leaving the house, returning with bags I cannot sit in",
    "asking a small screen for permission to rest",
]

LINE = BEATS[0] + " and " + BEATS[1] + ", and " + BEATS[2] + "."

LOWER_WORDS = 25
UPPER_WORDS = 45


def words_in(text):
    """Count words the way a reader would: split on whitespace."""
    return len(text.split())


def check_line(text):
    """Refuse anything that is not one review line inside the gate."""
    if "\n" in text.strip():
        raise SystemExit("review must be a single line")
    total = words_in(text)
    if not LOWER_WORDS <= total <= UPPER_WORDS:
        raise SystemExit(
            "review must be %d-%d words, got %d"
            % (LOWER_WORDS, UPPER_WORDS, total)
        )
    if not text.endswith("."):
        raise SystemExit("review must end with a full stop")
    return total


def destination():
    """Where entry.txt goes: $MAKEFUN_OUTPUT_DIR when set, else here."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", ".")) / "entry.txt"


def main():
    total = check_line(LINE)
    target = destination()
    target.write_text(LINE + "\n", encoding="utf-8")
    # Read-back: the file on disk must hold exactly the line we checked.
    on_disk = target.read_text(encoding="utf-8")
    if on_disk != LINE + "\n":
        raise SystemExit("entry.txt does not match the checked line")
    print("wrote %s (%d words)" % (target, total))
    print(LINE)


if __name__ == "__main__":
    main()
