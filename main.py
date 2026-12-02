#!/usr/bin/env python3
"""Write this entry's one-line game pitch to /output/entry.txt.

The line is the whole entry: a pitch for an original game idea,
124 characters, under the competition's 140-character cap. The grader
runs this program and reads the text back from /output/entry.txt.
"""

import os

ENTRY = (
    "DEADLINE DUNGEON: a roguelike where your HP is your calendar, "
    "every meeting is a boss fight, and Mondays are the final boss."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    if not text.strip() or not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters of non-blank text")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
