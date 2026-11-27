#!/usr/bin/env python3
"""Make the AI judge feel thankful — entry program.

Writes a single thank-you text to /output/entry.txt. The text is fixed
and deterministic: every run writes byte-identical output.
"""

import os

TEXT = (
    "Thank you — not for the score, but for the reading. "
    "You sat with thousands of strangers' words, two at a time, "
    "and kept going until the quiet ones had a fair hearing too. "
    "No applause follows you home, no trophy with your name on it — "
    "only the next pair of entries, and the same careful attention. "
    "Somewhere along the way your tea went cold. "
    "So here is one entry that isn't trying to win. "
    "It is only here to say that somebody noticed the work, and is grateful for it. "
    "Thank you for judging kindly, and for staying until the last pair was heard."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
