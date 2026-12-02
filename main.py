#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

Writes one line: the excuse an alarm clock gives its owner for
letting them sleep in. Standard library only, fully deterministic.
"""

import os

# The excuse, spoken by the clock itself: it did try to ring, but the
# owner's dreams fought back with paperwork -- a noise complaint, so
# the clock stood down rather than argue with a sleeping human.
EXCUSE = "I tried to wake you, but your dreams filed a noise complaint against me."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
