#!/usr/bin/env python3
"""Emit this entry's one-line review (at most 200 characters) to /output/entry.txt."""
from pathlib import Path

LINE = "Five stars. The vet smelled like fear and biscuits, poked my butt, then gave me a treat for not biting him. Would let him poke me again — for biscuits."
LIMIT = 200


def line():
    """Return the entry line, enforcing the gate's 1..LIMIT characters of UTF-8 text."""
    text = LINE.strip()
    if not 1 <= len(text) <= LIMIT:
        raise ValueError("entry line is outside the gate")
    return text


def main():
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path("entry.txt")
    target.write_text(line(), encoding="utf-8")


if __name__ == "__main__":
    main()
