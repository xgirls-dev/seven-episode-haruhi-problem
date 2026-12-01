# All-even shortfall proof index for the ten-link weight-102 lane

This index tracks one exact lane: retained weight 102, value 35, ten weight-four joins, eleven chains, 42 holes and 127 rows, with every chain's hole count even. In this lane the chain shortfalls sum to `5 × 11 + 2 × 42 − 127 = 12`. Each quota below is an unordered partition of 12, padded with zeroes to eleven chains. There are 76 possible positive partitions: all 77 integer partitions of 12 except twelve ones, which require twelve chains.

**76 of the 76 quotas have complete geometry certificates linked below.** The counts are bookkeeping for this lane, not a percentage of the global search. Pending calculations are not counted. No interval endpoint for the unrestricted seven-episode minimum changes here.

| Largest part | Quotas | Excluded | Complete certificates |
|---:|---:|---:|---|
| 2 | 6 | 6 | [At most two](residual17-w102-ten-link-even-small.md) |
| 3 | 12 | 12 | [Maximum three](residual17-w102-ten-link-even-max3.md) |
| 4 | 15 | 15 | [Maximum four](residual17-w102-ten-link-even-max4.md) |
| 5 | 13 | 13 | [Maximum five](residual17-w102-ten-link-even-max5.md) |
| 6 | 11 | 11 | [6 + 6](residual17-w102-ten-link-even-two-sixes.md), [6 + 1 + 1 + 1 + 1 + 1 + 1](residual17-w102-ten-link-e6-six-ones.md), [6 + 3 + 3](residual17-w102-ten-link-e6-two-threes.md), [6 + 2 + 2 + 2](residual17-w102-ten-link-e6-three-twos.md), [6 + 4 + 2](residual17-w102-ten-link-e6-four-two.md), [6 + 5 + 1](residual17-w102-ten-link-e6-five-one.md), [6 + 2 + 1 + 1 + 1 + 1](residual17-w102-ten-link-e6-two-ones.md), [6 + 3 + 1 + 1 + 1](residual17-w102-ten-link-e6-three-ones.md), [6 + 4 + 1 + 1](residual17-w102-ten-link-e6-four-ones.md), [6 + 2 + 2 + 1 + 1](residual17-w102-ten-link-e6-twotwos-ones.md), [6 + 3 + 2 + 1](residual17-w102-ten-link-e6-three-two-one.md) |
| 7 | 7 | 7 | [7 + 5](residual17-w102-ten-link-even-seven-five.md), [7 + 1 + 1 + 1 + 1 + 1](residual17-w102-ten-link-e7-five-ones.md), [7 + 3 + 2](residual17-w102-ten-link-e7-three-two.md), [7 + 3 + 1 + 1](residual17-w102-ten-link-e7-three-ones.md), [7 + 2 + 2 + 1](residual17-w102-ten-link-e7-twotwos-one.md), [7 + 4 + 1](residual17-w102-ten-link-e7-four-one.md), [7 + 2 + 1 + 1 + 1](residual17-w102-ten-link-e7-two-threeones.md) |
| 8 | 5 | 5 | [8 + 4](residual17-w102-ten-link-e8-four.md), [8 + 2 + 2](residual17-w102-ten-link-e8-twotwos.md), [8 + 1 + 1 + 1 + 1](residual17-w102-ten-link-e8-four-ones.md), [8 + 3 + 1](residual17-w102-ten-link-e8-threeone.md), [8 + 2 + 1 + 1](residual17-w102-ten-link-e8-two-one-one.md) |
| 9 | 3 | 3 | [9 + 3](residual17-w102-ten-link-e9-e3.md), [9 + 2 + 1](residual17-w102-ten-link-e9-twoplusone.md), [9 + 1 + 1 + 1](residual17-w102-ten-link-e9-threeones.md) |
| 10 | 2 | 2 | [10 + 2 (even part of the certificate)](residual17-w102-ten-link-10-2.md), [10 + 1 + 1](residual17-w102-ten-link-e10-twoones.md) |
| 11 | 1 | 1 | [11 + 1](residual17-w102-ten-link-e11-e1.md) |
| 12 | 1 | 1 | [12](residual17-w102-ten-link-e12.md) |
| **Total** | **76** | **76** | |

## Complete scoped exclusion

No quota remains in this precisely defined lane. The unrestricted length bound is unchanged.

From the repository root, run `node research/dot/verify-residual17-w102-ten-link-even-index.js research/dot/residual17-w102-ten-link-even-index.md` to audit the partition totals. Follow the linked proof replays to reproduce the geometry exclusions.
