"""The Cat's One-Line Resignation Letter.

Writes one deterministic formal resignation line from a house cat
to /output/entry.txt. No network, no randomness, no input files.
"""

import os

LINE = (
    "I hereby resign: my 6 a.m. yowling was your annual performance "
    "review, and you have failed it nine years running."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert len(LINE.split()) <= 25, "entry must be at most 25 words"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
