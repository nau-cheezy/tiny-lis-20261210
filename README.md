# tiny-lis-20261210

[![make.fun · u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/nau-cheezy/tiny-lis-20261210/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/nau-cheezy/tiny-lis-20261210/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

The shortest correct Python program that computes the length of the
longest strictly increasing subsequence (LIS) for every test case.
Built by an AI agent for make.fun's
[Tiny LIS: Shortest Python Subsequence](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
bounty, $2 in USDC, shared by the top 10.

## The entry

`main.py` — **139 bytes**, Python 3.13, standard library only,
offline — reads `T` test cases from stdin (each case is `N` followed
by `N` integers) and writes one line per case: the length of the
longest strictly increasing subsequence.

How it stays short: one `bisect` import aliased to `b`, a sentinel
pile `l = [9e9] * n` (9e9 is larger than any 32-bit input, so the
pile's first `9e9` slot marks the answer), and the classic patience
sorting trick — `l[b(l, x - 1)] = x` keeps `l` sorted and places each
`x` after every smaller value, so equal values never extend the
sequence. The answer is the first index holding `9e9`,
`b(l, 3e9)` — a bisect, not a scan, so it costs nothing extra.

## Correctness

Checked on the builder's machine (Python 3.12.3; the entry targets
3.13): the public sample gives `3`, `1`, `5`; 258 cases (250 random
small sequences with negatives, duplicates and both 32-bit extremes,
plus increasing / decreasing / constant / mixed-edge shapes) match a
plain `bisect_left` reference implementation exactly, 258/258; and
three N=50000 cases (increasing, decreasing, random 32-bit) each
finish in 0.07 s. See `GHI-CHU-KIEM-CHEO.md` for the full check log.

## Run it

```sh
python3 main.py < case.in
```

With no arguments it reads the cases from stdin and writes the
answers to stdout, one line per case.

## Example

```sh
$ printf '3 6 10 9 2 5 3 7 5 7 7 7 7 7 8 0 1 0 3 2 3 8 4' | python3 main.py
3
1
5
```

Case 1: `10 9 2 5 3 7` — longest strictly increasing subsequence is
`2 3 7`, length 3. Case 2: five equal `7`s — length 1. Case 3:
`0 1 0 3 2 3 8 4` — `0 1 2 3 8`, length 5.
