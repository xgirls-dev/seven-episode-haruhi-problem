# Twenty two-odd ten-link quotas with maximum shortfall three

Scope: weight 102, value 35, ten weight-four joins, 42 holes and 127 rows. Exactly two of the eleven chains have odd holes. Every shortfall is at most three and at least one equals three. This excludes a separate family from the [two-odd maximum-shortfall-two certificate](residual17-w102-ten-link-two-odd-small.md).

Every odd chain has shortfall at least two. Their possible pairs of shortfalls are (2,2), (2,3), and (3,3), leaving even-chain shortfall budgets of eight, seven, and six. Partition each remaining budget into ones, twos and threes and pad the nine even chains with zeros. In the (2,2) case a three is required among the even chains. The three groups have five, eight and seven quotas, respectively.

The joint traversal uses the 198 normalized templates generated from the pinned caps. The two initial catalogues agree in full geometry. It tracks the remaining holes, shortfall, number of odd chains, and whether a three is still required. Reversal allows the initial shape to be no larger than the terminal shape. Actual placements make exact weight-four joins and satisfy both the interval caps and circular-class disjointness.

All 198 starting templates are exhausted in both ownership modes, without a completion. Root 0 has 370 first moves and root 1 has 450. First moves 0 and 1 of root 0 were further split, each at all 294 eligible second moves. Independent traversal counts agree at every depth. The replay checks contiguous coverage and subtracts the repeated ancestor visits during aggregation. The complete certificate counts 1,440,238,740 visits per mode.

```sh
node research/dot/verify-residual17-w102-ten-link-two-odd-max3-input.js capD.txt capD_r.txt /tmp/haruhi-two-odd-max3.txt
c++ -O3 -std=c++20 research/dot/verify-residual17-w102-ten-link-two-odd-max3.cpp -o /tmp/haruhi-two-odd-max3
node research/dot/verify-residual17-w102-ten-link-two-odd-max3-replay.js /tmp/haruhi-two-odd-max3.txt /tmp/haruhi-two-odd-max3
```

The optional suffix arguments are a root index, a first-move start, and, where applicable, a second-move start. For example, `0 1 288` audits the final second-move shard for root 0 and first move 1. The overall 5,901–5,905 range is unchanged.
