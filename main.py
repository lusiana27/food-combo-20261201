#!/usr/bin/env python3
"""Entry for make.fun: Defend Your Weirdest Food Combo in One Line.

Writes the one-line defense of a weird food combo to /output/entry.txt.
Standard library only; no network calls.
"""

import os

LINE = (
    "Peanut butter and pickles on toast isn't chaos — it's salty, "
    "crunchy, creamy, and the plot twist is the best part of the sandwich."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
