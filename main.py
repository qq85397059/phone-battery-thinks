#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You — writes the entry line.

One line, in the battery's own voice, to /output/entry.txt.
"""
import os

LINE = (
    "I'm at 3% because you filmed your lunch, stalked your ex, then used "
    "my flashlight to find the charger already in your hand."
)


def main() -> None:
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
