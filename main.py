"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Deterministic entry writer: writes the 280-char formula to /output/entry.txt.
Pure standard library only.
"""

import os

ENTRY = (
    "HOOK 0-2:6:00 alarm;'AI farmed overnight—broke.' "
    "CAPS:word-by-word bold low yellow=$ pops. "
    "BEATS:0-2;2-7 bal↑;7-12 02:00 farm;12-18 03:30 stake re-hook;"
    "18-23 05:00 claim;23-26 FAIL;26-30 bal+Q 'breaks tonight?' "
    "TOOLS:Runway/ElevenLabs/CapCut 9:16/30fps. "
    "SERIES:same look,new loop."
)


def validate(entry):
    """Gate: 1-280 chars, UTF-8, not only whitespace."""
    assert isinstance(entry, str), "entry must be str"
    assert 1 <= len(entry) <= 280, "entry must be 1-280 chars, got %d" % len(entry)
    assert entry.strip(), "entry must not be only whitespace"
    entry.encode("utf-8")
    return True


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
