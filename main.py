#!/usr/bin/env python3
"""Write a one-line excuse for forgetting a birthday to /output/entry.txt."""

import os

LINE = (
    "I remembered at 11:58 p.m., panicked, and typed HAPPY BIRTHDAY into "
    "my calculator app — it just said 0, which honestly felt like a "
    "review of me as a friend."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
