# o3-e1s in the four-odd ten-link target

The quota `o3+e1+e1+e1+o2+o2+o2` is excluded at weight 102, value 35, ten weight-four links, 42 holes and 127 rows. Nine of twenty four-odd quotas are excluded. The unrestricted 5,901–5,905 range is unchanged.

Split by the hole count of the unique odd shortfall-three chain. Reversal puts this distinguished chain in the first six positions. The literal catalogue and resource bounds derive each displayed hole count and enumerate its exact normalized template-position roots. Grow from each anchor in both directions with [the central splice](residual17-w102-ten-link-o6.md). The independent bit-mask and explicit-mark modes agree on all depths and reject every complete target.

| Anchor holes | Normalized templates | Template-position roots | Visits per mode |
|--:|--:|--:|--:|
| 1 | 2 | 12 | 5,493,588 |
| 3 | 6 | 36 | 4,067,397 |
| 5 | 12 | 72 | 7,404,103 |
| 7 | 14 | 84 | 2,590,916 |
| 9 | 12 | 72 | 1,958,777 |
| 11 | 6 | 36 | 113,889 |

For anchor hole counts 3, use the local triple-role test before the central search. Each internal chain in a full sequence is the middle of three consecutive chains; each endpoint is an outer chain of such a triple. Normalize the middle chain and enumerate both exact neighboring joins, requiring pairwise disjoint circular classes, the two- and three-chain interval caps, and the available quota multiplicities. A template is allowed in a physical position only if some such triple gives it that role. Both representations calculate the test independently.

Total: 312 roots and 21,628,670 visits per mode. Among the three allocations whose odd shortfalls are 3+2+2+2, the even 3 and the even 1+1+1 are now excluded. Only the even 2+1 remains open in that subfamily.

```sh
node research/dot/verify-residual17-w102-ten-link-four-odd.js capD.txt capD_r.txt o3-e1s
```

Append a label such as `11/1` for one hole-count shard.
