#!/usr/bin/env python3
"""The Funniest Gym Excuse — make.fun entry.

Writes one line to /output/entry.txt: the funniest excuse for skipping
the gym today. Pure standard library, no network, no input, no secrets.
Deterministic: the same line every run.
"""

import os

EXCUSE = (
    "I drove to the gym, sat in the parking lot for twenty minutes, "
    "and decided the drive home counts as cardio."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
    # not only white space. Fail loudly instead of writing a bad entry.
    assert 1 <= len(EXCUSE) <= 200, f"excuse is {len(EXCUSE)} chars"
    assert EXCUSE.strip(), "excuse must not be only white space"
    assert "\n" not in EXCUSE, "excuse must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
