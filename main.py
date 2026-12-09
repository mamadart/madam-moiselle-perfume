#!/usr/bin/env python3
"""Madam Moiselle Perfume entry runner.

Reads the single perfume recipe from entry.txt beside this file and hands
the exact text to the make.fun harness through /output/entry.txt.
"""

import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(BASE, "entry.txt")
TARGET = "/output/entry.txt"


def fetch_recipe():
    with open(SOURCE, encoding="utf-8") as handle:
        line = handle.read().strip()
    if not line or "\n" in line:
        sys.exit("entry.txt must hold exactly one non-empty line")
    if len(line) > 280:
        sys.exit("entry exceeds the 280-character cap")
    return line


def main():
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as handle:
        handle.write(fetch_recipe())


if __name__ == "__main__":
    main()
