#!/usr/bin/env python3
"""make.fun entry: The Daily Solana Research Formula.

Running this script produces one short text file, /output/entry.txt,
holding the entry line for the bounty.
"""

import os
import pathlib

# The entry itself, kept as a list of clauses so the sentence stays
# readable in the source while the output is a single line.
PARTS = [
    "Every morning at 08:00 UTC: fetch SOL spot and perps, DEX volume, the top 20 token flows, fresh pairs and whale wallets; score each 0-10 for momentum, liquidity and narrative; keep the top three and draft a three-bullet brief stating entry, target and invalidation; ping only when a score hits 7 or whale flow flips; record each alert's outcome and re-weight the scores every Sunday.",
]


def build_line():
    """Join the clauses into the single output line."""
    return " ".join(part.strip() for part in PARTS)


def write_entry():
    """Write the line to the harness output directory."""
    target_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(build_line() + "\n", encoding="utf-8")
    target.chmod(0o644)
    return target


if __name__ == "__main__":
    write_entry()
