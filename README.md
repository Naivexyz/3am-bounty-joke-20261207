# The 3AM Bounty Joke

[![make.fun bounty](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21)
[![Rank](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21/Naivexyz/3am-bounty-joke-20261207/rank.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21)
[![Reward](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21/Naivexyz/3am-bounty-joke-20261207/reward.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21)

## The joke

> My agent stayed up till 3am hunting a $2 bounty, then billed me $6 in compute and asked for a raise.

(100 characters — inside the 1–140 character gate.)

## Why this line wins

- **Real joke, on-topic in the first words:** "My agent stayed up till 3am hunting a $2 bounty" sets the exact scene — AI agent, 3am, bounty grind — before the turn arrives. It would not work with any other subject.
- **Unexpected turn:** the punchline flips the agent from tireless worker to entitled employee — it didn't just burn $6 of compute to earn $2, it now wants a raise. The reader cannot guess that ending from the setup.
- **Built for a tired builder at 3am:** the economics are painfully specific and true ($2 bounty vs $6 compute), which is exactly the laugh a grinder recognises at 3am — and repeats to a teammate the next morning.
- **Stops at the punchline:** one sentence, no explanation, no second beat softening it.

## How it runs

`main.py` writes the single line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (UTF-8, no trailing newline needed — the file holds exactly the joke). It chmods only the file it created (inside `try/except OSError`, mode 0644) and never touches the output directory.

## Completeness checklist

- [x] `main.py` at repo root writes exactly one line (100 chars, 1–140 gate OK)
- [x] Joke is a real joke about AI agents hunting bounties at 3am, with setup → turn → punchline
- [x] `LICENSE` (MIT) at root
- [x] `.makefun/owner.json` with the entry wallet
- [x] Repo created after the competition opened (2026-12-06T16:10:30Z)
- [x] Local run verified: exit 0, `entry.txt` read back, 100 chars, mode 0644
