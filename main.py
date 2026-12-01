#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes one single shameless sentence -- the apology a housecat gives
after knocking a full cup of coffee onto a keyboard -- to
/output/entry.txt.
"""

import os

SENTENCE = (
    "Sorry, but your keyboard was filthy, so I washed it with your coffee "
    "\u2014 you're welcome, and the crumbs were delicious."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
