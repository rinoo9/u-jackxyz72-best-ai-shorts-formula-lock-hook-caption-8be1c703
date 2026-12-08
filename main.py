#!/usr/bin/env python3
"""Best AI Shorts Formula: Lock, Hook, Caption — deterministic entry writer.

Writes the formula entry to /output/entry.txt. Pure standard library,
no randomness, no network, no time dependence: the same entry every run.
"""

import os

ENTRY = "HOOK 0-2s:06:00 alarm,bal\u2191;'AI farmed while I slept.' Loop:what broke? CAPS:word-by-word,Impact bold,lower-third,yellow=$,red=risk. BEATS:0-2 hook;2-7 farm;7-13 stake;13-19 claim re-hook;19-24 FAIL;24-30 bal+Q. TOOLS:Runway/11Labs/CapCut. SERIES:same alarm+hook+caps,new coin."

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Deterministic by construction: ENTRY is a fixed literal, so every
    # run writes byte-identical output regardless of environment or time.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
