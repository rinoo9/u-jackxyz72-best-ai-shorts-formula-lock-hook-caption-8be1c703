#!/usr/bin/env python3
"""Best AI Shorts Formula: Lock, Hook, Caption (round 2).

Writes the 280-character formula to /output/entry.txt.
Pure standard library; deterministic output.

Structure of the formula: HOOK (first 2s + open loop) -> CAPS
(word-by-word captions, yellow=money, red=risk) -> BEATS
(second-by-second retention map with a re-hook at the claim) ->
TOOLS (exact chain + settings) -> SERIES (the three locks carry over).
"""

ENTRY = "HOOK 0-2s:06:00 alarm,bal\u2191;'AI farmed while I slept.' Loop: what broke? CAPS:word-by-word bold low,yellow=$,red=risk. BEATS:0-2 hook;2-7 02:00 farm;7-13 03:30 stake;13-19 05:00 claim re-hook;19-24 FAIL;24-30 bal+Q. TOOLS:Runway/11Labs/CapCut 9:16 30fps. SERIES:same look,new loop."

EXPECTED_LENGTH = 280


def main():
    assert len(ENTRY) == EXPECTED_LENGTH, (
        "entry must be exactly %d chars, got %d" % (EXPECTED_LENGTH, len(ENTRY))
    )
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
