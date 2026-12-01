#!/usr/bin/env python3
"""IceDealer: sell ice to a penguin in one line.

The entry program for make.fun's "Sell Ice to a Penguin in One Line"
bounty. It writes a single 197-character sales pitch to
``<output>/entry.txt``. The pitch turns the penguin from a buyer into a
dealer: one pebble buys the cube, three pebbles sell it on, and by spring
the whole floe is in his debt. No tired snow, cold or fish jokes; the laugh
comes from the hustle, and the reason to buy is profit.

Standard library only, fully deterministic: the same bytes on every run.
"""

import os

# The pitch: 197 characters, plain ASCII, no trailing newline.
LINE = (
    "Sir, buy my cube for one pebble, sell it to the leopard seal for "
    "three; you're not a customer, you're the only ice dealer in "
    "Antarctica, and business is booming: by spring, the whole floe "
    "owes you."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
