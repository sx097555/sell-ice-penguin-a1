#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — make.fun entry.

Writes one sales line, at most 199 characters, that sells ice to a
penguin, to /output/entry.txt (and prints it). The angle: a penguin
has lived on ice his whole life and never owned a single flake of
it — so sell him ice he can actually own.
"""

import os
import sys

PITCH = (
    "You've lived on ice your whole life and never owned a single "
    "flake — it's all rented. My hand-chipped glacier cubes are "
    "colder than your ex's heart, perfect for a fish martini. "
    "First bag free."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(PITCH) <= 199:
        print(f"pitch is {len(PITCH)} chars, must be 1-199", file=sys.stderr)
        sys.exit(1)
    assert PITCH.strip(), "pitch must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(PITCH)
    print(f"({len(PITCH)} characters)")


if __name__ == "__main__":
    main()
