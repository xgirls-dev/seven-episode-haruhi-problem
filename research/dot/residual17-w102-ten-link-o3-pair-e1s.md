# Two even shortfall-one chains with odd shortfalls 3+3+2+2

Scope: weight 102, value 35, ten weight-four links, 42 holes and 127 rows. This rules out `e1+e1+o3+o3+o2+o2`. The five other chains have even holes and zero shortfall. With [the even shortfall-two case](residual17-w102-ten-link-o3-pair-e2.md), both even allocations for odd shortfalls 3+3+2+2 are excluded. Fourteen of the twenty four-odd quotas are closed. The unrestricted 5,901–5,905 interval does not change.

## Maximum even anchor and reversal

Distinguish chains of maximum hole count among the two even shortfall-one chains. Partition by the maximum and its exact multiplicity m. The literal local catalogue supplies the hole counts; the maximum zero with multiplicity one is impossible before geometry.

For the remaining shards, normalize a distinguished anchor and extend on both sides with exact weight-four joins, disjoint circular classes and interval caps. The local triple-role test is applied in both ownership modes.

The 4/2 shard uses a smaller set of anchor positions. If j and k are the first and last marked positions, numbered from zero in a word of N chains, then j + (N−1−k) ≤ N−m. At least one orientation has its first marked position at most floor((N−m)/2). For N=11 and m=2 that is position 4. This is a prefix of the usual anchor catalogue, so only these 15 starts are needed.

The 0/2 and 2/2 shards additionally use the earliest marked chain as anchor. Choose the orientation with j+k ≤ N−1; reversal always provides one. A chosen anchor at u=j then has no earlier marked chain and all other marks are at positions at most N−1−u. The verifier enforces both conditions. No orientation constraint is taken from counts observed during search.

| Maximum even anchor holes | Multiplicity | Template-position roots | States visited per mode |
|--:|--:|--:|--:|
| 0 | 1 | 0 | 0 |
| 0 | 2 | 5 | 234,846 |
| 2 | 1 | 12 | 1,247,787 |
| 2 | 2 | 10 | 2,001,480 |
| 4 | 1 | 18 | 4,159,483 |
| 4 | 2 | 15 | 4,998,387 |
| 6 | 1 | 24 | 2,894,999 |
| 6 | 2 | 24 | 2,101,144 |
| 8 | 1 | 18 | 2,437,350 |
| 8 | 2 | 18 | 1,423,996 |
| 10 | 1 | 12 | 39,126 |
| 10 | 2 | 12 | 26,824 |

Across all shards, the bit-mask and explicit class-mark modes agree on **168 roots and 21,565,422 visits**. Neither finds a full sequence.

```sh
node research/dot/verify-residual17-w102-ten-link-four-odd.js capD.txt capD_r.txt o3-pair-e1s
```

An optional last argument selects a shard, for example `0/2`.
