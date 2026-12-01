#!/usr/bin/env python3
"""Standup Alibi Sprint — write one excuse sentence to /output/entry.txt.

Stdlib only, no network, deterministic.
"""

import os

SENTENCE = (
    "Sorry I missed standup — the lift jammed between the 7th and 8th "
    "floors with me, my laptop and 4% battery, and it only let me out "
    "once the meeting was already over."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
