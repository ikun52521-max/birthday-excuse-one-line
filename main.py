#!/usr/bin/env python3
"""Write a one-line excuse for forgetting a birthday to /output/entry.txt."""

import os

SETUP = "With two minutes left, I typed HAPPY BIRTHDAY into my calculator; "
PUNCHLINE = (
    "it returned 0 — less a math error than a brutally accurate "
    "review of me as a friend."
)
LINE = SETUP + PUNCHLINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
