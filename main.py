"""Wallet Yelp review entry.

Writes exactly one line to /output/entry.txt: the wallet's own
two-star review of its owner — sat on all day, blamed for being
empty, and quietly keeping every receipt as evidence.
"""

import os

LINE = (
    "★★☆☆☆ Would not be sat on again: eight hours under him, "
    'a 2 a.m. $58 "vintage" tee he already owns, and he calls ME empty. '
    "Sir, I kept both receipts. I'm the archive."
)


def main():
    """Write the single review line to the output file."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
