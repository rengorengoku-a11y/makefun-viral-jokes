#!/usr/bin/env python3
"""Viral AI One-Line Jokes entry.

Writes exactly one original one-line joke, as plain UTF-8 text, to
entry.txt in the output directory: $MAKEFUN_OUTPUT_DIR when set (local
testing), otherwise /output, the path the competition gate reads.
Deterministic: the same joke on every run, no randomness, no network,
no dependencies beyond the Python 3.13 standard library.
"""

import os
from pathlib import Path

JOKE = (
    "Adulthood is Googling whether the leftovers are still safe "
    "with a fork already in your mouth."
)


def main() -> None:
    # Gate guard: one line, 1 to 280 characters, not only whitespace.
    assert 1 <= len(JOKE) <= 280
    assert "\n" not in JOKE and JOKE.strip() == JOKE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
