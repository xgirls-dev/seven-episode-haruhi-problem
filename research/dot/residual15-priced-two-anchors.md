# All nine two-anchor cases in mask 8

Scope: the cost-137 W88/V38 single-hanger two-marker giant-ring branch. 9 original-bound-109 cases with markers `(0,6)` are excluded. Each case had three candidate anchor rows before the anchored audit and exactly two run rows after it. Both were excluded for each case, leaving 899 triples in this restricted branch. This is the entire group in that mask and marker pair with exactly two surviving anchor rows. The unrestricted playlist-length bound does not change.

| Borrow | Initial anchor options | Surviving literal row | Independently checked tree nodes |
|---|---:|---|---:|
| 1253460 | 3 | 1253460, 2534610 | 25 |
| 1253460 | 3 | 1253460, 2534610, 5346120, 3461250 | 9 |
| 1325460 | 3 | 1325460, 3254610 | 9 |
| 1325460 | 3 | 1325460, 3254610, 2546130, 5461320 | 9 |
| 1523460 | 3 | 1523460, 5234610 | 27 |
| 1523460 | 3 | 1523460, 5234610, 2346150, 3461520 | 9 |
| 1543260 | 3 | 1543260, 5432610 | 33 |
| 1543260 | 3 | 1543260, 5432610, 4326150, 3261540 | 7 |
| 6125340 | 3 | 4612530, 6125340 | 29 |
| 6125340 | 3 | 5346120, 3461250, 4612530, 6125340 | 15 |
| 6132540 | 3 | 2546130, 5461320, 4613250, 6132540 | 5 |
| 6132540 | 3 | 4613250, 6132540 | 19 |
| 6135240 | 3 | 4613520, 6135240 | 23 |
| 6135240 | 3 | 5246130, 2461350, 4613520, 6135240 | 11 |
| 6153420 | 3 | 2615340, 6153420 | 15 |
| 6153420 | 3 | 3426150, 4261530, 2615340, 6153420 | 37 |
| 6154320 | 3 | 2615430, 6154320 | 29 |
| 6154320 | 3 | 4326150, 3261540, 2615430, 6154320 | 7 |

## Certificate and replay

The [checker](verify-residual15-priced-two-anchors.js) regenerates the complete port tiers through +2 in cell `12354` and +3 in cell `13452`. Every unenumerated tier remains a relaxed escape. It then generates a binary proof tree: each split partitions the possible signatures on one interface, or the exact patterns and the escape in one cell. The proposed signed integer prices are just certificate data.

The verifier independently recomputes supported patterns and integer bounds to a fixed point, without trusting any search deletions. The price of a common interface signature cancels across its two cells. Summing each cell's least reduced cost gives a lower bound, and conditioning both sides on one signature gives a bound for that value. A node is certified only when the bound or lack of support rules it out, or both children are certified. This excludes even the relaxed port model, so it also excludes any actual ring.

From the repository root:

```sh
node research/dot/verify-residual15-priced-two-anchors.js
# Or replay one borrowed entry:
node research/dot/verify-residual15-priced-two-anchors.js 1253460
```

The run must independently close both literal rows per requested entry. Branch node counts can depend on candidate order; incomplete tables cannot be used as complete, and an interrupted or capped search is not a proof.
