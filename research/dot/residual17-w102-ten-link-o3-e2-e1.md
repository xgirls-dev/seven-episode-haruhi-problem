# o3-e2-e1 in the four-odd ten-link target

The quota `o3+e2+e1+o2+o2+o2` is excluded at weight 102, value 35, ten weight-four links, 42 holes and 127 rows. Ten of twenty four-odd quotas are excluded. The unrestricted 5,901–5,905 range is unchanged.

Split by the hole count of the unique odd shortfall-three chain. Reversal puts this distinguished chain in the first six positions. The literal catalogue and resource bounds derive each displayed hole count and enumerate its exact normalized template-position roots. Grow from each anchor in both directions with [the central splice](residual17-w102-ten-link-o6.md). The independent bit-mask and explicit-mark modes agree on all depths and reject every complete target.

| Anchor holes | Normalized templates | Template-position roots | Visits per mode |
|--:|--:|--:|--:|
| 1 | 2 | 12 | 6,059,052 |
| 3 | 6 | 36 | 6,529,522 |
| 5 | 12 | 72 | 10,613,494 |
| 7 | 14 | 84 | 4,773,438 |
| 9 | 12 | 72 | 3,980,712 |
| 11 | 6 | 36 | 353,629 |

For anchor hole counts 1, 3, 5, 7, use the local triple-role test before the central search. Each internal chain in a full sequence is the middle of three consecutive chains; each endpoint is an outer chain of such a triple. Normalize the middle chain and enumerate both exact neighboring joins, requiring pairwise disjoint circular classes, the two- and three-chain interval caps, and the available quota multiplicities. A template is allowed in a physical position only if some such triple gives it that role. Both representations calculate the test independently.

Total: 312 roots and 32,309,847 visits per mode. All three even allocations are now excluded when the odd shortfalls are 3+2+2+2: even 3, 2+1 and 1+1+1.

```sh
node research/dot/verify-residual17-w102-ten-link-four-odd.js capD.txt capD_r.txt o3-e2-e1
```

Append a label such as `11/1` for one hole-count shard.
