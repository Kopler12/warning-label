# The Most Honest Warning Label for Humans

[![make.fun · u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![rank](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/Kopler12/warning-label/rank.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![reward](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/Kopler12/warning-label/reward.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)

An entry for the make.fun bounty
**"The Most Honest Warning Label for Humans"** — the funniest, most
painfully accurate one-line warning label that should come printed on the
box of a human being.

## What it does

`main.py` writes a single warning label — one line of plain text — to
`/output/entry.txt`. That is the whole submission: one label, judged
pairwise against the other entries on how well it reads as a warning label,
how universally true it is, and how hard the line lands.

## The label

> WARNING: This human runs on caffeine, spite, and deadlines. Do not shake. Side effects include overthinking, unscheduled naps, and finishing everything at 2 a.m.

## How to run

```sh
python3 main.py
```

This creates `/output/entry.txt` (making `/output` if needed) containing
exactly the label above, followed by a trailing newline.

The program is deterministic: no network, no randomness, and it reads
nothing outside this repository.
