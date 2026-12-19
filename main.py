#!/usr/bin/env python3
"""Entry for Save the Burnt Rice: A Three-Step Kitchen Rescue.

Exactly 3 steps, 1-280 characters: kill the heat, rescue the clean
top rice into a fresh pot, let a slice of bread absorb the burnt
smell, then fluff and serve.
"""
import os

ENTRY = "Step 1: Kill the heat; do not scrape the bottom. Step 2: Move the clean top rice to a fresh pot, lay bread on top, cover 10 min to absorb the burnt smell. Step 3: Fluff with a fork, add 1 tbsp hot water; serve, leaving the scorched crust behind."
LIMIT = 280


def main():
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    assert ENTRY.count("Step ") == 3
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
