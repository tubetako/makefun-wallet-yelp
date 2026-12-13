#!/usr/bin/env python3
"""Wallet Yelp: a worn-out wallet reviews its owner's spending.

Specifics only a wallet would know carry the joke: the 2:13 a.m.
desk duck, the ninth silent month of a gym subscription, and the
owner blaming the wallet for being mysteriously light.
"""

import os
from pathlib import Path

ENTRY = (
    "★☆☆☆☆ At 2:13 a.m. he bought a $38 desk duck, renewed GymApp "
    "Premium for the ninth silent month, then called me 'mysteriously light'."
)
MAX_CHARS = 199


def output_dir() -> Path:
    """Pick the grader output folder, falling back to ./output locally."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    shared = Path("/output")
    if shared.is_dir() and os.access(shared, os.W_OK):
        return shared
    return Path("./output")


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.startswith("★")  # star-rating energy opens the review
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
