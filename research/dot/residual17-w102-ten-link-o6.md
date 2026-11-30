# Central-chain splice for four odd chains at weight 102

This eliminates the shortfall quota `o6 + o2 + o2 + o2` at ten links, 42 holes, 127 rows, and value 35. The other seven chains in this quota have shortfall zero and even holes. This is one of the four-odd quotas; it does not close the four-odd branch or change the unrestricted bound. The [six-odd branch](residual17-w102-ten-link-six-odd.md) is already excluded.

## Why the central anchor covers the whole quota

A full sequence has a unique odd shortfall-six chain. Split by its hole count. After removing that chain, all earlier chains form one contiguous sequence and all later chains form another; either may be empty. Taking the largest total cap over all hole and chain splits is a necessary upper bound on the remaining rows. The verifier uses that bound, the independent-chain cap, and two literal catalogue constructions to derive the supported hole counts, with no assumed anchor template.

Normalize the selected anchor's first entry to `0123456`. Reversing the entire word preserves the resources and maps the anchor in position j to position 12−j. Thus checking every anchor position from 1 through 6 covers existence. The verifier checks reversal is an involution on the normalized templates and preserves their shape. Central growth fills the shorter still-missing side first until one endpoint is reached, then the other side. This choice just fixes the order of construction: a particular full candidate has a particular predecessor and successor at each exposed join.

To prepend a chain, enumerate the 24 candidate predecessor exits whose final three symbols match the exposed entry, keep exactly weight-four overlaps, and determine the unique relabeling from the normalized predecessor exit. Appending uses the analogous exact successor rule. Both modes check disjoint circular classes globally. Every newly made interval must fit its verified cap, and feasible left/right resource splits are checked before trying joins.

## Replay

BigInt ownership masks and explicit class marks agree across all eleven shards. The visits count each eligible central root separately, not full words. No shard reaches eleven chains.

| Holes in the shortfall-six chain | Eligible normalized roots | Visited states per mode |
|--:|--:|--:|
| 1 | 5 | 2,888 |
| 3 | 174 | 71,826 |
| 5 | 894 | 379,830 |
| 7 | 2,208 | 972,285 |
| 9 | 3,354 | 1,568,888 |
| 11 | 3,816 | 1,500,279 |
| 13 | 3,156 | 1,070,680 |
| 15 | 1,980 | 480,918 |
| 17 | 1,068 | 213,964 |
| 19 | 372 | 29,370 |
| 21 | 84 | 9,228 |

Total: 6,300,156 visits per mode. For holes 17, 19 and 21, a separate forward splice also exhausted the same targets with no solution.

```sh
node research/dot/verify-residual17-w102-ten-link-o6.js capD.txt capD_r.txt
```

Supply a last argument such as `21` to replay only that hole shard.
