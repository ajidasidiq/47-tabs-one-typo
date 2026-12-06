#!/usr/bin/env python3
"""47 Tabs, One Typo — make.fun entry.

Writes the funniest one-line reason an AI agent gives for opening
47 browser tabs to fix a single typo, to /output/entry.txt.
"""
import os

LINE = "The typo was in the tab title, so I opened 47 tabs to make sure the other 46 weren't lying to me."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
