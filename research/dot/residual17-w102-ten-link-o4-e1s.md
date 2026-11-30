# The two even shortfall-one chains with one odd shortfall-four chain

Scope: weight 102, value 35, ten weight-four links, 42 holes and 127 rows. This rules out the quota `o4+o2+o2+o2+e1+e1`. The five other chains have zero shortfall and even hole counts. Together with [the even shortfall-two case](residual17-w102-ten-link-o4-e2.md), this closes both even allocations when the odd shortfalls are 4+2+2+2. Twelve of the twenty four-odd quotas are excluded. The unrestricted 5,901–5,905 interval does not change.

## Complementary partitions

The unique odd shortfall-four chain has an odd hole count. If it has at least nine holes, distinguish that chain and split by its exact hole count. The literal catalogue gives 9, 11, 13, and 15 for this part.

If the odd shortfall-four chain has at most seven holes, enforce that upper limit in the literal catalogue. Distinguish an even shortfall-one chain of maximum hole count among the two and split by that maximum and its multiplicity. This is complementary to the first part. For either part, the full word or its reversal puts at least one distinguished chain among the first six. The replay verifies the normalized template reversal preserves the resource counts.

Both parts use the [central splice](residual17-w102-ten-link-o6.md) with local triple roles: a chain can occupy a position only if its required physical role occurs in a legal three-chain run with exact seams, disjoint circular classes and compatible interval caps.

| Part | Hole count of anchor | Multiplicity | Roots | Visits per mode |
|---|--:|--:|--:|--:|
| Odd anchor, high | 9 | 1 | 189 | 1,689,624 |
| Odd anchor, high | 11 | 1 | 115 | 557,076 |
| Odd anchor, high | 13 | 1 | 53 | 187,322 |
| Odd anchor, high | 15 | 1 | 14 | 20,779 |
| Even anchor, low odd | 0 | 1 | 0 | 0 |
| Even anchor, low odd | 0 | 2 | 6 | 20,513 |
| Even anchor, low odd | 2 | 1 | 12 | 71,909 |
| Even anchor, low odd | 2 | 2 | 12 | 342,586 |
| Even anchor, low odd | 4 | 1 | 18 | 571,255 |
| Even anchor, low odd | 4 | 2 | 18 | 1,157,405 |
| Even anchor, low odd | 6 | 1 | 24 | 887,443 |
| Even anchor, low odd | 6 | 2 | 24 | 602,289 |
| Even anchor, low odd | 8 | 1 | 13 | 804,587 |
| Even anchor, low odd | 8 | 2 | 13 | 437,182 |
| Even anchor, low odd | 10 | 1 | 2 | 3,734 |
| Even anchor, low odd | 10 | 2 | 2 | 1,293 |

The missing category at hole count 0 and multiplicity 1 is impossible before geometry. Across the two parts, both ownership modes agree on 515 roots and 7,354,997 visits, with no full sequence.

```sh
node research/dot/verify-residual17-w102-ten-link-four-odd.js capD.txt capD_r.txt o4-e1s-high
node research/dot/verify-residual17-w102-ten-link-four-odd.js capD.txt capD_r.txt o4-e1s-low
```

An optional last argument selects a shard, for example `15/1` or `10/2`.
