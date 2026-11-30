# o3-triple-e1 in the four-odd ten-link target

The quota `e1+o3+o3+o3+o2` is excluded at weight 102, value 35, ten weight-four links, 42 holes and 127 rows. Fifteen of twenty four-odd quotas are excluded. The unrestricted 5,901–5,905 range is unchanged.

Split by the hole count of the unique even shortfall-1 chain. Reversal puts this distinguished chain in the first six positions. The literal catalogue and resource bounds derive each displayed hole count and enumerate its exact normalized template-position roots. Grow from each anchor in both directions with [the central splice](residual17-w102-ten-link-o6.md). The independent bit-mask and explicit-mark modes agree on all depths and reject every complete target.

| Anchor holes | Normalized templates | Template-position roots | Visits per mode |
|--:|--:|--:|--:|
| 0 | 1 | 6 | 2,495,888 |
| 2 | 2 | 12 | 5,590,465 |
| 4 | 3 | 18 | 5,748,925 |
| 6 | 4 | 24 | 2,168,231 |
| 8 | 3 | 18 | 1,517,338 |
| 10 | 2 | 12 | 34,321 |

For anchor hole counts 0, 2, 4, 6, 8, 10, use the local triple-role test before the central search. Each internal chain in a full sequence is the middle of three consecutive chains; each endpoint is an outer chain of such a triple. Normalize the middle chain and enumerate both exact neighboring joins, requiring pairwise disjoint circular classes, the two- and three-chain interval caps, and the available quota multiplicities. A template is allowed in a physical position only if some such triple gives it that role. Both representations calculate the test independently.

Total: 90 roots and 17,555,168 visits per mode. This excludes the 3+3+3+2 odd shortfall partition with one even shortfall-one chain. The other odd-extra-three partitions remain open.

```sh
node research/dot/verify-residual17-w102-ten-link-four-odd.js capD.txt capD_r.txt o3-triple-e1
```

Append a label such as `11/1` for one hole-count shard.
