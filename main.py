#!/usr/bin/env python3
"""Your Game Character's One-Line Yelp Review of How You Play.

A deterministic, stdlib-only program for the make.fun bounty of the
same name. It writes exactly one English line (at most 199 characters)
to ``entry.txt`` in the output directory: a frosty two-star Yelp-style
review from a knight whose player hoarded every healing potion for an
emergency that, from the knight's side of the screen, was him.

No network, no randomness, no clock and no model call: the same line
comes out on every run, in the grader's sandbox and locally alike.
"""

import os
import sys

# The entry. 179 characters: star-rating energy up front, one concrete
# player habit (99 potions hoarded, never drunk), specific numbers
# (99 / 43 / 3%), the knight's voice ("Sir"), and the twist saved for
# the final clause.
ENTRY = (
    "2 stars. He hoarded 99 healing potions 'for the real emergency,' "
    "died 43 times to the tutorial rat on 3% health, and rolled credits "
    "with all 99 unopened. Sir, I was the emergency."
)

MAX_CHARS = 199


def validate(entry: str) -> str:
    """Return ``entry`` unchanged, or raise if it would fail the gate.

    The gate wants UTF-8 text of 1 to 199 characters, not only white
    space; the brief wants a single line. Checking here means a bad
    edit fails loudly at build time instead of silently at grading.
    """
    if not entry.strip():
        raise ValueError("entry must not be empty or only white space")
    if entry != entry.strip():
        raise ValueError("entry must not start or end with white space")
    if any(char in entry for char in "\n\r\t"):
        raise ValueError("entry must be a single line, with no tabs")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters; the limit is {MAX_CHARS}"
        )
    entry.encode("utf-8")  # raises if the text is not encodable
    return entry


def output_dir() -> str:
    """Where ``entry.txt`` goes: $MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> int:
    entry = validate(ENTRY)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
