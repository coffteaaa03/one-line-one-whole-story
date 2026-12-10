#!/usr/bin/env python3
"""One Line, One Whole Story: make.fun entry (team 2).

Writes one complete tiny story in a single line to /output/entry.txt.
Self-contained: standard library only, no network, no files outside the repo.
"""

import os

TEXT = "Mara, 62, sold her Brighton bakery after thirty-one years, then on her first free Tuesday walked the pier at dawn and finally tasted her own bread warm."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
