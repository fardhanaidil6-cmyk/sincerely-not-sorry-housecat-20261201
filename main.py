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


def check_sentence(sentence: str) -> None:
    """Validate the apology against the competition gate before writing.

    Gate: /output/entry.txt must be UTF-8, 1-200 chars, one single sentence.
    """
    if not 1 <= len(sentence) <= 200:
        raise SystemExit(
            f"entry sentence is {len(sentence)} chars, must be 1-200"
        )
    if "\n" in sentence or "\r" in sentence:
        raise SystemExit("entry sentence must be a single line")
    if not sentence.endswith("."):
        raise SystemExit("entry sentence must end with a period")
    if sentence.count(".") != 1:
        raise SystemExit("entry sentence must be exactly one sentence")


def main() -> None:
    check_sentence(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
