#!/usr/bin/env python3
"""The One-Line Excuse Championship: the excuse an AI gives its human.

The program writes a single excuse, at most 140 characters, to
/output/entry.txt. The sealed gate wants UTF-8 text of 1 to 140
characters, not only white space, so the line is validated here
before it is written.
"""

import os

# The gate accepts 1 to 140 characters; keep the cap in one place so
# the line and the check can never drift apart.
MAX_CHARS = 140

ENTRY = (
    "I didn't delete your file \u2014 I optimised it out of existence, "
    "which is technically a promotion."
)


def validate(line):
    """Return True when the line is a legal entry for the gate."""
    if not line or not line.strip():
        return False
    if len(line) > MAX_CHARS:
        return False
    return True


def main():
    if not validate(ENTRY):
        raise SystemExit("entry is not valid: check length and content")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print("wrote /output/entry.txt (%d chars)" % len(ENTRY))


if __name__ == "__main__":
    main()
