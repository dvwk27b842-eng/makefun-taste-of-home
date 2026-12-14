#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — writes the entry line."""
import os

LINE = (
    "Mum's tomato egg noodles: fry eggs first in smoking-hot oil till "
    "lacy and golden, fold them back at the very end so they stay silky "
    "in the glossy sauce \u2014 that sizzle still calls me to dinner."
)


def main() -> None:
    # Gate: UTF-8 text, 1-200 characters, a single line.
    assert LINE.strip() and "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
