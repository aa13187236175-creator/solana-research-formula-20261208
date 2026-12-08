#!/usr/bin/env python3
"""The Daily Solana Research Formula \u2014 make.fun entry.

Writes a single line to /output/entry.txt.
"""

import os

LINE = ('Daily Solana research formula, 08:00 UTC: 1) Pull SOL price, DEX volume, top-20 token flows, new pairs and whale wallets. 2) Score each 0-10 on momentum, liquidity and narrative. 3) Rank, keep the top 3, write a 3-bullet brief with entry and invalidation. 4) Alert only on score 7+ or a whale-flow flip. 5) Log every alert with its outcome and retrain the weights weekly.')


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
