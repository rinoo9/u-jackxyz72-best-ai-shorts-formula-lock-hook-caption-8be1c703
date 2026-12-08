# Best AI Shorts Formula — Lock Hook, Caption & Retention

[![make.fun](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![rank](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/rinoo9/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/rank.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![reward](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/rinoo9/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/reward.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)

A compact, repeatable formula for making AI Shorts (60s or under) — hook template, caption system and retention beat map — applied beat by beat to "I Let My AI Farm a Testnet While I Slept". Built for the [make.fun](https://make.fun) bounty **Best AI Shorts Formula — Lock Hook, Caption & Retention**.

## The formula

`main.py` writes the entry (280 characters) to `/output/entry.txt`:

> HOOK 0-2:6:00 alarm;'AI farmed overnight—broke.' CAPS:word-by-word bold low yellow=$ pops. BEATS:0-2;2-7 bal↑;7-12 02:00 farm;12-18 03:30 stake re-hook;18-23 05:00 claim;23-26 FAIL;26-30 bal+Q 'breaks tonight?' TOOLS:Runway/ElevenLabs/CapCut 9:16/30fps. SERIES:same look,new loop.

- **Hook (0–2s):** a 06:00 phone-alarm close-up, first line "AI farmed overnight—broke." — the open loop is whether it profited.
- **Captions:** word-by-word, bold, low on frame; money/time words in yellow so the numbers pop.
- **Retention:** second-by-second beats with a named re-hook at 03:30 and a FAIL beat at 23–26s, ending on the balance plus the question tomorrow's Short answers.
- **Tools:** Runway (generate), ElevenLabs (voice), CapCut (captions + cut), 9:16, 30fps.
- **Series:** same opening frame and caption look every night, a new open loop each Short.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Pure Python standard library, no dependencies.
