#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line.

Writes one line of plain text -- a cat's name and the reason for it --
to /output/entry.txt.
"""

# One fond, specific sentence in the owner's voice: name first, reason second.

import os

LINE = (
    "Pudding got her name at her first Christmas dinner, when she sat "
    "down in the trifle, and she's expected a place at the table ever since."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = LINE.strip()
    # Self-check: exactly one line, 1-280 characters, non-blank.
    assert line, "entry line must not be blank"
    assert "\n" not in line and "\r" not in line, "entry must be exactly one line"
    assert 1 <= len(line) <= 280, "entry must be 1-280 characters, got %d" % len(line)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    print(line)
    print("chars: %d" % len(line))


if __name__ == "__main__":
    main()
