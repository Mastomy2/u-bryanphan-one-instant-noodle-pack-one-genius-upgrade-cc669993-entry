#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes exactly one sentence (1-180 UTF-8 characters) to /output/entry.txt.
Deterministic, Python 3 stdlib only, no network, no input files.

The sentence's beats, mapped to the judge brief: one single upgrade
(brown butter finished with soy sauce — the ramen shop's aroma-oil move);
deliciousness (foaming, glossy, nutty, restaurant-grade); practicality
(butter + soy, any home kitchen, one pan, one minute); vivid detail
(foaming butter, every strand turning glossy); single best focus
(it commits to this one upgrade, no list, no hedge).
"""

import os
from pathlib import Path

LINE = "Swirl a knob of foaming brown butter and soy sauce through the noodles until every strand turns glossy, nutty, and unmistakably restaurant-grade."

def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if not (1 <= len(text) <= 180):
        raise ValueError(f"entry is {len(text)} chars, must be 1-180")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")

if __name__ == "__main__":
    main()
