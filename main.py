#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single line -- the funniest excuse for being late to work --
to /output/entry.txt. Deterministic and self-contained: no input, no
network, no randomness. The line is 105 characters, inside the
competition's 1-120 character cap.
"""

import os

EXCUSE = (
    "A cat sat on my keyboard and refused to move until I'd given it "
    "a full performance review \u2014 I'm here now."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    if not 1 <= len(EXCUSE) <= 120:
        raise ValueError(
            "excuse must be 1-120 characters, got {}".format(len(EXCUSE))
        )
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != EXCUSE + "\n":
        raise ValueError("read-back mismatch: entry.txt does not match the excuse")
    print("Wrote {} characters to {}".format(len(EXCUSE), OUTPUT_PATH))


if __name__ == "__main__":
    main()
