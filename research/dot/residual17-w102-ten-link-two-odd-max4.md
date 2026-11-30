# Thirty two-odd ten-link quotas with maximum shortfall four

Scope: retained weight 102, value 35, ten weight-four joins, 42 holes and 127 rows. Exactly two of the eleven chains have odd holes. All chain shortfalls are at most four, and at least one is four. The shortfalls sum to 12. An odd-hole chain has shortfall at least two. For sorted odd shortfall pairs (2,2), (2,3), (2,4), (3,3), (3,4), and (4,4), the remaining nine even chains yield 5, 3, 9, 2, 6, and 5 quotas, respectively.

The pinned input enumerates 652 normalized chain templates. It uses the already proved [shortfall-budget-four interval caps](defect17-shortfall-budget34.md). The exact forward walk fixes the initial entry at 0123456, joins chains only at weight four, and checks that no circular class is reused. It checks all ending intervals against their row caps. Its suffix table uses remaining holes, shortfall, odd count, and whether a four is still required. Reversal allows the ending shape to be at least the initial shape in (holes, shortfall) order. These restrictions are necessary conditions only.

## Why some branch placements can share a replay

For a prefix ending at permutation e, relabel all symbols by the unique bijection taking e to 0123456. The relabeling sends the prefix's occupied circular-class mask to a normalized occupied set. Two prefixes with identical normalized sets and identical resource histories admit exactly the same possible completions: they have the same normalized last exit and the same constraints on future shapes, and relabeling preserves every class collision and weight-four join.

At the first move the root is fixed; at the second move both root and first move are fixed. For those two alias levels the earlier resource histories are therefore already equal. It suffices to compare the new totals (holes, shortfall, odd count, has-four flag) along with the normalized mask. The bit and literal modes independently recompute those keys and agree on the assigned representatives. This is a coverage argument, not an estimate of visits saved. Only whole subtrees actually searched are attested by depth counts; aliases do not fabricate visits.

The final replay checks that every initial template and every required move window is covered, either directly or by one of these proved equivalences. First, second, and third moves are all explicitly covered where a full root replay was split. Both ownership modes agree on each recorded depth vector. No complete 11-chain walk exists in the 30 quotas. The overall range remains 5,901–5,905.

```sh
node research/dot/verify-residual17-w102-ten-link-two-odd-max4-input.js capD.txt capD_r.txt /tmp/haruhi-odd4.txt
c++ -O3 -std=c++20 research/dot/verify-residual17-w102-ten-link-two-odd-max4.cpp -o /tmp/haruhi-odd4
node research/dot/verify-residual17-w102-ten-link-two-odd-max4-replay.js /tmp/haruhi-odd4.txt /tmp/haruhi-odd4
```

Append `coverage-only` to audit how the recorded windows cover the search space without rerunning the geometry. Append `smoke` to check the numbering and alias derivations and replay a small window of every depth.
