#!/usr/bin/env python3
"""Drama Queen Houseplant -- the plant's own one-line complaint.

A houseplant that nobody has watered gets one dramatic line about the
neglect. The program saves that line to /output/entry.txt and prints it.

Standard library only, fully deterministic, no network.
"""

import sys

LINE = "You watered your coffee machine every morning and left me here rehearsing my own funeral in the sun."


def main():
    # Gate: exactly one line, between 1 and 140 characters long.
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert LINE.count("\n") == 0, "line must not contain a newline"
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)
    sys.stdout.write(LINE + "\n")


if __name__ == "__main__":
    main()
