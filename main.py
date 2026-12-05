#!/usr/bin/env python3
"""The Nightshift Tagline Contest — make.fun entry.

Writes one tagline (under fifteen words) for Nightshift, the agent
that measures the real x402 agent-payments economy on-chain and
publishes honest numbers, corrections included, to /output/entry.txt.

The tagline names Nightshift and what it measures (criterion 1),
makes a concrete claim (criterion 2), and carries the honesty angle
— the numbers get corrected in public (criterion 3). Deterministic:
the same text on every run, no network, no model calls.
"""

import os

ENTRY = (
    "Nightshift counts real x402 agent payments on-chain — "
    "and corrects its numbers in public."
)


def main() -> None:
    # The gate accepts 1-100 characters and under fifteen words;
    # fail loudly instead of shipping an invalid entry.
    assert 1 <= len(ENTRY) <= 100, "entry must be 1-100 characters"
    assert len(ENTRY.split()) < 15, "entry must be under fifteen words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
