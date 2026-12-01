#!/usr/bin/env python3
"""Write the One Word for Monday entry to entry.txt.

The entry is a single word offered as the new name of Monday: nothing
else, no pitch and no explanation, just the word itself. It is written
deterministically: the same bytes come out on every run, from any
working directory.

Usage:
    MAKEFUN_OUTPUT_DIR=/path/to/out python3 main.py

The output directory is taken from MAKEFUN_OUTPUT_DIR, else OUTPUT_DIR,
else /output. The entry is written to <output dir>/entry.txt.
"""

import os
import sys

# The entry: one word to replace Monday.
#
# "Sparkday" -- the spark that lights the week. It reads as a name, not
# a description or a joke: a -day compound built the way Monday and
# Tuesday are built, so it sits on a calendar without explanation. Two
# crisp syllables, spark-day, easy to say out loud and to remember after
# hearing it once. It is brisk, not gloomy: a spark is ignition, the
# week's first energy, the opposite of dreading the alarm. And it slides
# into ordinary sentences wherever Monday goes -- "Sparkday morning",
# "see you on Sparkday", "back to work on Sparkday".
ENTRY = "Sparkday"

MAX_CHARS = 20


def validate(text: str) -> None:
    """Enforce the sealed scorer's gate: UTF-8, 1-20 chars, one word.

    A replacement weekday name is letters only: no digits, hyphens or
    punctuation smuggled in, so the word prints cleanly on a calendar.
    """
    text.encode("utf-8")  # raises if not encodable
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text.strip() != text:
        raise ValueError("entry must not have leading/trailing white space")
    if any(ch.isspace() for ch in text):
        raise ValueError("entry must be a single word with no spaces")
    if not text.isalpha():
        raise ValueError("entry must be letters only, got %r" % text)


def output_dir() -> str:
    """Resolve the output directory: absolute path only."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def main() -> int:
    validate(ENTRY)
    out_dir = output_dir()
    if not os.path.isabs(out_dir):
        raise ValueError("output dir must be an absolute path, got %r" % out_dir)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print("wrote %s (%d characters)" % (path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
