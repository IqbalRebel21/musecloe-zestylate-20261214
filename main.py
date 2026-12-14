"""The Funniest One-Line Late Excuse — make.fun entry.

Writes a single-sentence excuse for being late to /output/entry.txt.
The line stacks a specific, recognizable scene (a self-checkout accusing
you of stealing your own tote bag) with an authority escalation, and the
funny beat lands in the final clause.
"""

import os

ENTRY = (
    "Sorry I'm late — the self-checkout accused me of stealing my own "
    "tote bag, so the attendant had to acquit me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
