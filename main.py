#!/usr/bin/env python3
"""Entry 3 for the funniest-excuse-for-skipping-a-meeting bounty.

Writes one line, the funniest excuse for skipping a meeting, to
/output/entry.txt. The gate requires UTF-8 text of 1 to 140 characters,
a single line, not only white space, with no trailing newline.
"""

import os

LINE = "The meeting moved to a room that doesn't exist on any floor plan, and I've been looking for it since nine."


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(LINE)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and confirm the file holds exactly the line, byte for byte.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("entry.txt does not match the line exactly")
    print(f"wrote /output/entry.txt ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
