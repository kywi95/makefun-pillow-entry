#!/usr/bin/env python3
"""Write the pillow's funniest one line to the entry output file."""

from pathlib import Path

# Revision: the pillow resigns over late-night scrolling, with receipts.
LINE = "My pillow resigned at 3:12 AM: Rizky, I signed up for sleep, not 47 scrolls."


def main() -> None:
    assert "\n" not in LINE and len(LINE) < 100
    for destination in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(LINE + "\n", encoding="utf-8")
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
