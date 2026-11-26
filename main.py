#!/usr/bin/env python3
"""Write one single-line joke excusing a missed deadline.

The excuse is a single line, at most 200 characters, in the voice of a
person caught out: a concrete named thing ate the time, and the punch
lands on the final image.
"""

from pathlib import Path

# The bounty gate caps the entry at 200 characters on a single line.
MAX_CHARS = 200

LINE = (
    "The report was done at noon, then I opened it to fix one typo "
    "and Word helpfully reformatted all 60 pages into a ransom note."
)


def main() -> None:
    # The sealed gate only accepts 1-200 characters of UTF-8 text on a
    # single line, so refuse to write anything that would fail it.
    if not 1 <= len(LINE) <= MAX_CHARS or "\n" in LINE or not LINE.strip():
        raise ValueError("entry line must be a single line of 1-200 chars")
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
