"""Adulthood, Reviewed in One Sentence — entry program.

Writes one single-line product-review sentence about being an adult
(at most 25 words, 1-160 characters) to /output/entry.txt.
Python 3.13, standard library only. Deterministic.
"""

import os
import sys

LINE = (
    "Two stars: I spend all day deciding what to defrost, "
    "then eat toast over the sink like it was the plan."
)


def main() -> int:
    line = LINE
    if not line.strip() or len(line) > 160:
        return 1
    if len(line.split()) > 25:
        return 1
    if "\n" in line or "\r" in line:
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        if f.read() != line:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
