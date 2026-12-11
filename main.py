#!/usr/bin/env python3
"""Entry for make.fun's "The Funniest One-Line Excuse for Being Late".

Writes exactly one line — one original, human excuse for being late —
to /output/entry.txt.
"""

import os

EXCUSE = (
    "I left the house on time, but my cat sat on my shoes and I legally "
    "couldn't move until she forgave me."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = EXCUSE.strip()
    assert line, "excuse must not be empty"
    assert "\n" not in line, "excuse must be exactly one line"
    assert len(line) <= 120, f"excuse is {len(line)} chars, over the 120 limit"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
