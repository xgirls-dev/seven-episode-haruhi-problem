# Fifteen even-only ten-link quotas with maximum shortfall four

Scope: retained weight 102, value 35, ten weight-four joins, 42 holes, and 127 rows. All eleven chains have even hole counts. The shortfalls sum to 12 and each is at most four, with at least one equal to four. There are 15 quotas: ten with one four, four with two fours, and one with three fours. This branch is disjoint from the prior maximum-shortfall-two and maximum-shortfall-three branches.

The pinned geometry input regenerates all 360 normalized templates, comparing two local catalogues for all shapes, exits, and class sequences. Start each candidate at entry 0123456. Check exact weight-four joins, class disjointness against the entire prefix, and interval row caps. As in the [small even-only proof](residual17-w102-ten-link-even-small.md), reversing a physical chain sequence allows its final shape to be at least its first in (holes, shortfall) order. The suffix feasibility table uses this endpoint restriction and tracks the budget of remaining holes and shortfall and whether a four is still required. These tests are necessary only.

The complete run covers the 360 roots in 100 contiguous root ranges. Ten heavier roots are replayed as contiguous first-move windows. First moves 0 and 1 of root 0 are further split across 478 eligible second moves each. The manifest verifies contiguous coverage in each dimension and counts duplicated ancestor visits only once. Literal class marks and bit-mask membership agree on the depth vector in every leaf shard, totaling **1,663,936,848 visits per mode**. Neither traversal reaches depth 11.

```sh
node research/dot/verify-residual17-w102-ten-link-even-max4-input.js capD.txt capD_r.txt /tmp/haruhi-even4.txt
c++ -O3 -std=c++20 research/dot/verify-residual17-w102-ten-link-even-max4.cpp -o /tmp/haruhi-even4
node research/dot/verify-residual17-w102-ten-link-even-max4-replay.js /tmp/haruhi-even4.txt /tmp/haruhi-even4
```

Optional suffix arguments select a root range start, then a first-move window start, then a second-move window start if present. For example, `0 0 0` runs one second-move shard. This closes 15 quotas of one target and does not alter the overall 5,901–5,905 range.
