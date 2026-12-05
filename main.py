#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes one original one-line joke about AI to /output/entry.txt.
Gate (from the kit's RULES.txt): UTF-8 text, 1-280 characters,
a single line, not only whitespace.
"""

import os
import sys

JOKE = (
    "I asked an AI to write my dating profile and it listed my red flags "
    "under 'features' \u2014 apparently I'm not a bug, I'm a premium plan "
    "nobody wants to renew."
)


def self_check(text: str) -> None:
    assert isinstance(text, str) and text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"


def main() -> int:
    self_check(JOKE)
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    print(f"wrote {len(JOKE)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
