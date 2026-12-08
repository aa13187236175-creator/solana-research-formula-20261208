#!/usr/bin/env python3
"""make.fun entry: The Daily Solana Research Formula.

Running this script produces one short text file, /output/entry.txt,
holding the entry line for the bounty.
"""

import os
import pathlib

# The entry itself: one plain string, so the output formula is exactly
# what was written — no joining, no surprises.
ENTRY_LINE = (
    "Every morning at 08:00 UTC: pull SOL spot and perps, DEX volume, "
    "top-20 token flows, fresh pairs and whale wallets; score each 0-10 on "
    "momentum, liquidity and narrative; shortlist the top three and write a "
    "three-bullet brief with entry, target and invalidation; alert only on "
    "a score of 7+ or a whale-flow flip, never on noise; log every alert's outcome and "
    "re-weight the scores each Sunday, so the formula learns what actually "
    "worked."
)


def build_line():
    """Return the single output line, trimmed of stray whitespace."""
    return ENTRY_LINE.strip()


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
