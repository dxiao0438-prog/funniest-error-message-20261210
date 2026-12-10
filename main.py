#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes one funny single-sentence error message for an everyday human
problem to /output/entry.txt. Deterministic, standard library only,
no network, no clock.
"""

import os

ENTRY = (
    "ERR_BATTERY_001: Your phone is at 1%, and it has chosen to spend "
    "its final moments showing you this error instead of your boarding pass."
)

OUTPUT_PATH = "/output/entry.txt"

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 180
# characters, not only white space. Fail loudly here rather than ship
# an invalid entry.
MAX_CHARS = 180
MAX_WORDS = 25


def main() -> None:
    line = ENTRY.strip()
    assert 1 <= len(line) <= MAX_CHARS, f"entry is {len(line)} chars"
    assert len(line.split()) <= MAX_WORDS, f"entry is {len(line.split())} words"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
