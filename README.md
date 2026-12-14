# Tiny LIS

[![make.fun · u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/yangguang155/makefun-x-tiny-lis/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/yangguang155/makefun-x-tiny-lis/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

Golfed patience-sorting LIS: `python3 main.py` reads `/input/<id>.in`, writes strictly-increasing subsequence lengths to `/output/<id>.out`.

## Notes
- `bisect_left` plus slice assignment `d[j:j+1]=[x]` both replaces a tail and appends past the end, so one statement covers both cases.
- The int stream is consumed through one map iterator, so case boundaries need no index bookkeeping.
- `[0]*n` loops and a walrus-bound `__next__` shave the remaining bytes; equal values replace rather than extend, keeping the subsequence strictly increasing.
- Verified on the public sample (3, 1, 5) and against an O(n^2) brute force on random cases including int32 extremes.
