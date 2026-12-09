# One Line, One Excuse: The AI Runs Late

[![Competition](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![Rank](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/m1651/makefun-ai-runs-late/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/leaderboard)
[![Reward](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/m1651/makefun-ai-runs-late/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)

A program that outputs a single short line: the funniest excuse an AI
assistant can offer for being late to work.

## How it works

`main.py` writes one line to `/output/entry.txt`:

> Sorry I'm late -- I left on time, but my GPS rerouted me through three of my own hallucinations.

The excuse is written in an AI assistant's own voice: only an assistant
could be late because its navigation led it through its own
hallucinations. It is crisp, self-contained on one line, and the angle --
machine logic turned into a reason for lateness -- is one nobody has
heard before.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Requires Python 3 only, no dependencies, no network.
