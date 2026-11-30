# o5-e1 in the four-odd ten-link target

The quota `e1+o5+o2+o2+o2` is excluded at weight 102, value 35, ten weight-four links, 42 holes and 127 rows. Seventeen of twenty four-odd quotas are excluded. The unrestricted 5,901–5,905 range is unchanged.

Split by the hole count of the unique even shortfall-1 chain. Reversal puts this distinguished chain in the first six positions. The literal catalogue and resource bounds derive each displayed hole count and enumerate its exact normalized template-position roots. Grow from each anchor in both directions with [the central splice](residual17-w102-ten-link-o6.md). The independent bit-mask and explicit-mark modes agree on all depths and reject every complete target.

Before the central search, keep one representative of each normalized local footprint with identical holes, rows, entry, exit and owned circular classes. Substitution preserves both boundary seams, all other overlap checks and every chain resource cap.

| Anchor holes | Normalized templates | Template-position roots | Visits per mode |
|--:|--:|--:|--:|
| 0 | 1 | 6 | 1,201,101 |
| 2 | 2 | 12 | 2,277,159 |
| 4 | 3 | 18 | 3,193,809 |
| 6 | 4 | 24 | 866,154 |
| 8 | 3 | 13 | 592,651 |
| 10 | 2 | 2 | 2,361 |

For anchor hole counts 0, 2, 4, 6, 8, 10, use the local triple-role test before the central search. Each internal chain in a full sequence is the middle of three consecutive chains; each endpoint is an outer chain of such a triple. Normalize the middle chain and enumerate both exact neighboring joins, requiring pairwise disjoint circular classes, the two- and three-chain interval caps, and the available quota multiplicities. A template is allowed in a physical position only if some such triple gives it that role. Both representations calculate the test independently.

Total: 75 roots and 8,133,235 visits per mode. This closes the final even shortfall-one allocation. The remaining three four-odd quotas have all twelve shortfall units on odd chains.

```sh
node research/dot/verify-residual17-w102-ten-link-four-odd.js capD.txt capD_r.txt o5-e1
```

Append a label such as `11/1` for one hole-count shard.
