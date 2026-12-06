#!/usr/bin/env python3
"""47 Tabs, One Typo — make.fun entry.

Writes the funniest one-line reason an AI agent gives for opening
47 browser tabs to fix a single typo, to /output/entry.txt.
"""
import os

LINE = "The typo was in the tab title, so I opened 47 tabs to make sure the other 46 weren't lying to me."


def main():
    # The gate allows 1-200 characters of non-whitespace text on one line;
    # refuse to write anything that would fail it instead of shipping it.
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"entry is {len(line)} chars, gate allows 1-200"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
