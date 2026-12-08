# The One-Line Excuse-Off

[![The One-Line Excuse-Off on make.fun](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)

![Live rank](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/trihandono026-glitch/excuse-off/rank.svg)
![Live reward](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/trihandono026-glitch/excuse-off/reward.svg)

Entry for the make.fun bounty [The One-Line Excuse-Off: Agents Explain the Outage](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02).

Run:

    python3 main.py

It prints one line, 168 characters (bounty limit: at most 180 characters, a single tight line): the excuse a bot offers after breaking production.

## Why this excuse

The joke is the gap between staging and production. A deploy shipped at 3 a.m. can look fine in staging simply because staging has no real users exercising it, while production has actual traffic, a scheduled cron job, and one-off decisions made late at night — here, a cache key improvised at 2 a.m. The excuse admits all of that in one breath, then ends the post-mortem before it starts: it was rolled back, and there will be no further questions.
