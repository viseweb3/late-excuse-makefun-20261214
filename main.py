#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late — the line you'd actually send."""

import os

ENTRY = "Sorry I'm late — traffic was fine, but my bed made a very convincing counteroffer, and honestly, it won."


def main():
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} characters, over the 140 limit"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
