# o4-e2 in the four-odd ten-link target

The quota `e2+o4+o2+o2+o2` is excluded at weight 102, value 35, ten weight-four links, 42 holes and 127 rows. Eleven of twenty four-odd quotas are excluded. The unrestricted 5,901–5,905 range is unchanged.

Split by the hole count of the unique even shortfall-2 chain. Reversal puts this distinguished chain in the first six positions. The literal catalogue and resource bounds derive each displayed hole count and enumerate its exact normalized template-position roots. Grow from each anchor in both directions with [the central splice](residual17-w102-ten-link-o6.md). The independent bit-mask and explicit-mark modes agree on all depths and reject every complete target.

| Anchor holes | Normalized templates | Template-position roots | Visits per mode |
|--:|--:|--:|--:|
| 0 | 1 | 6 | 1,452,296 |
| 2 | 3 | 18 | 2,321,496 |
| 4 | 5 | 30 | 1,958,462 |
| 6 | 7 | 42 | 924,163 |
| 8 | 7 | 42 | 1,138,704 |
| 10 | 7 | 42 | 150,849 |
| 12 | 5 | 14 | 25,758 |
| 14 | 3 | 2 | 2,103 |

For anchor hole counts 0, 2, 4, 6, 8, 10, 12, 14, use the local triple-role test before the central search. Each internal chain in a full sequence is the middle of three consecutive chains; each endpoint is an outer chain of such a triple. Normalize the middle chain and enumerate both exact neighboring joins, requiring pairwise disjoint circular classes, the two- and three-chain interval caps, and the available quota multiplicities. A template is allowed in a physical position only if some such triple gives it that role. Both representations calculate the test independently.

Total: 196 roots and 7,973,831 visits per mode. For odd shortfalls 4+2+2+2 the even allocation 2 is now excluded. The even allocation 1+1 still requires its complementary anchor checks.

```sh
node research/dot/verify-residual17-w102-ten-link-four-odd.js capD.txt capD_r.txt o4-e2
```

Append a label such as `11/1` for one hole-count shard.
