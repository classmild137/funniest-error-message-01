#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes one funny single-sentence error message for an everyday human
problem to /output/entry.txt. Stdlib only, deterministic.
"""

import os

MESSAGE = (
    "Error ALM_418: You have snoozed this alarm 7 times; "
    "your morning has been reclassified as a myth."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
