# Final two eleven-link quotas at weight 102

Scope: weight 102, eleven weight-four links, 126 rows, 36 holes, value 35. The even shortfall quota `1+1+1+1+1+1` is excluded. The second part excludes the last quota, `2+2+1+1`.

Partition by the maximum hole count H among the six shortfall-one chains, and its multiplicity m. The checker regenerates the only six possible values of H from the literal catalogue and checks each multiplicity from one through six. It restricts at least one chain attaining H to the first six positions. If none appears there, reverse the underlying word: all attaining chains move into the first six. Reversal preserves the weights, hole counts, and disjoint circular classes. The checker also validates the normalized reversal involution and preservation of the mark identifying a maximal chain in each literal shard.

Both exact splices agree on all counters. No full sequence survives. The table gives visited prefixes (counting the root), not an unconditional prefix bound.

| H | m=1 | m=2 | m=3 | m=4 | m=5 | m=6 |
|--:|--:|--:|--:|--:|--:|--:|
| 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2 | 1 | 1 | 1 | 1 | 1 | 207 |
| 4 | 1,869 | 9,031 | 22,056 | 37,473 | 36,310 | 15,867 |
| 6 | 77,873 | 105,561 | 118,078 | 90,960 | 32,590 | 582 |
| 8 | 192,001 | 216,766 | 197,064 | 45,152 | 1 | 1 |
| 10 | 74,284 | 71,861 | 15,097 | 1 | 1 | 1 |

```sh
node research/dot/verify-residual17-w102-final-quotas.js capD.txt capD_r.txt
```

Append a shard label such as `ones/4/3` to check only that case. These calculations do not change the unrestricted interval for the minimum.

## Two shortfall-two chains and two shortfall-one chains

Distinguish the unordered hole-count pair `(lo, hi)` of the two shortfall-two chains. The literal catalogue has even counts from 0 through 14, yielding 36 pairs with repetition allowed. Require a shortfall-two chain at `hi` among the first six positions. This is without loss by the same reversal, whether one or two chains attain `hi`. The checker confirms complete pair coverage and the mark-preserving reversal involution for each shard. No full sequence survives either replay; the counts agree in both modes.

| lo / hi | 0 | 2 | 4 | 6 | 8 | 10 | 12 | 14 |
|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| 0 | 181,750 | 417,001 | 433,455 | 217,642 | 363,261 | 155,306 | 150,816 | 156,693 |
| 2 |   | 414,198 | 521,199 | 250,624 | 352,305 | 162,352 | 140,975 | 146,549 |
| 4 |   |   | 436,321 | 235,384 | 311,461 | 109,933 | 105,014 | 104,333 |
| 6 |   |   |   | 149,164 | 220,043 | 66,001 | 58,979 | 57,335 |
| 8 |   |   |   |   | 225,724 | 73,670 | 66,309 | 63,731 |
| 10 |   |   |   |   |   | 40,746 | 37,027 | 33,791 |
| 12 |   |   |   |   |   |   | 31,228 | 25,879 |
| 14 |   |   |   |   |   |   |   | 18,502 |

There are 6,534,701 visited prefixes per mode across these disjoint target shards, counting each root. These counts use the full-target caps, not an unrestricted prefix bound. Use a label such as `twos/12/14` to isolate one shard.

## What is closed

All sixteen parity and shortfall quotas are now excluded for value 35, weight 102, and eleven weight-four links: the [first three](residual17-w102-slack.md), [six via caps](residual17-w102-cap-splice.md), [two at the parity step](residual17-w102-parity.md), [three with a distinguished chain](residual17-w102-e3-shards.md), and the final two above. This does not close the weight-102 cases with fewer links or the mixed-component profiles.
