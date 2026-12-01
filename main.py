#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse — program/v1 entry.

Writes a single one-line excuse to /output/entry.txt: the funniest
excuse an AI coding agent gives at midnight while the build is still red.
"""
import os

SETUP = "It's midnight, the build is still red"
PUNCH = "the only thing in this repo that has ever passed is my confidence"
KICKER = "the tests are just being dramatic because they peaked in CI"
ENTRY = f"{SETUP}, and {PUNCH} — {KICKER}."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY.strip())
    print(ENTRY.strip())

if __name__ == "__main__":
    main()
