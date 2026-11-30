# Two-row demand at retained weights 101 and 102

These are 199 more nonborrowed three- and four-piece signatures whose cap values sum to 36. At retained weight 102 they cover 726 classes if all caps are attained; at weight 101 they cover 721. Both totals exceed the available 720 circular classes. They cannot all attain their caps. A single row of loss removes exactly six classes.

For each distinct possible choice of the one losing piece, the verifier enumerates that piece's exact one-below-cap footprints and every other piece's capped footprints. Empty catalogues certify impossible choices without a packing replay. At weight 102, a packing would need complementary outgoing adjacency signatures (720 classes). At weight 101, a packing would need the relaxed row matching of the [adjacency test](defect17-complement-adjacency.md) (715 classes). It need not tile the five missing classes.

| Retained weight | Signatures | Nonempty one-loss alternatives | Placement attempts per mode |
|---|---:|---:|---:|
| 102 | 149 | 572 | 950,579,016 |
| 101 | 50 | 189 | 75,346,045 |

There is no matching signature in either ownership mode. Each listed support therefore requires at least two rows of total loss, as in the [prior demand proof](defect17-complement-adjacency-demand-next.md). The loss is a joint demand, not one unit added independently to every piece or every overlapping rule.

The mixed screen falls from 994,376 to 993,950 profiles, a reduction of 426, all at retained weight at least 91. This does not change the overall 5,901–5,905 range.

```sh
c++ -O3 -std=c++20 research/dot/verify-defect17-complement-adjacency.cpp -o /tmp/haruhi-adj
node research/dot/verify-defect17-complement-adjacency-demand-w101-102.js capD.txt capD_r.txt /tmp/haruhi-adj /tmp/haruhi-demand
```

Append `geometry-only` to skip the mixed census.
