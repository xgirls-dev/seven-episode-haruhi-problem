# Six shortfall-one chains at weight 102

Scope: weight 102, eleven weight-four links, 126 rows, 36 holes, value 35. The even shortfall quota `1+1+1+1+1+1` is excluded. Exactly fifteen of sixteen [shortfall and parity quotas](residual17-w102-parity.md) are excluded in this branch. The last is `2+2+1+1`.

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
