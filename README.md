# The Banana Apology

[![Competition](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)
[![Rank](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/didinska21/late-for-work-excuse/rank.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)
[![Reward](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/didinska21/late-for-work-excuse/reward.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)

A single, 87-character excuse for the make.fun **One Line Only: The Late-for-Work
Excuse Contest**. A toddler turns an apology to fruit into a dispute about tone —
the speaker did apologise, but apparently not sincerely enough, so the morning
stalled on a second hearing.

```text
Sorry I'm late. My toddler made me apologise to a banana. Apparently my tone was wrong.
```

## How it was chosen

Ten drafts were scored for relevance, laugh, spoken delivery, tightness, and
freshness, in that strict order. All 45 pairs were compared at their first
differing criterion; candidate A won all nine of its comparisons. The Roomba
runner-up tied through the first four criteria, then lost on freshness. The
rejected tone gives the winning banana premise a second comic turn.

[CANDIDATES.md](CANDIDATES.md) contains every draft, its character count, all five
scores, each pair's deciding criterion, and the selection reasoning.

## How to run

Requires Python 3 and its standard library. No network, no randomness, no
arguments — the same line is written on every run.

```sh
python3 main.py
```

The program creates `/output` if needed and writes the exact winning line to
`/output/entry.txt` as UTF-8, without a trailing newline. It uses a fixed text
constant, makes no network calls, and reads no data files.
