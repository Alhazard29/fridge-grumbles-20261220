#!/usr/bin/env python3
"""Write the fridge's 2 AM complaint to /output/entry.txt."""

import os

ENTRY = (
    "Six years I've kept your wedding-cake top through 2 moves and the "
    "divorce. At 2:04 a.m. you ask what's still good in here. Commitment."
)


def main() -> None:
    # Gate: one line, 1-139 characters. Fail loudly rather than write
    # an invalid entry if the line is ever edited past the limit.
    if not 1 <= len(ENTRY) <= 139 or "\n" in ENTRY:
        raise ValueError(f"entry must be one line of 1-139 chars, got {len(ENTRY)}")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "wb") as f:
        f.write((ENTRY + "\n").encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
