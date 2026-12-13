#!/usr/bin/env python3
"""Print the fridge light's 3 a.m. testimony."""

import os

MAX_CHARS = 160

LINE = (
    "3 a.m.: you ate the last rendang 'just checking the salt,' and at "
    "breakfast you'll blame your brother — I saw you lick the spoon, "
    "then the fork."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
