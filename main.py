#!/usr/bin/env python3
"""The Houseplant's Long Memory - one line from the neglected houseplant."""
import os

LINE = "Don't mind me, I'll just keep leaning toward the window \u2014 it's the only thing in this house that still shows up for me."


def main():
    # Gate: one line, 1-200 chars, no setup, no explanation - just the note.
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
