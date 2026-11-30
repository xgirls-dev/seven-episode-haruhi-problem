# The near-maximum-link kernel at retained weight 99

A standard-configuration sequence cannot have 11 weight-four links, 33 holes and 123 rows. Its retained weight would be 99 and its retained value would be 35. In particular this excludes the corresponding single-retained-kernel stratum of the cost-137 search for a 5,902 lower bound. No complement test is reached, and other cost-137 strata remain open.

The [exact saturation argument](residual17-max-link-kernels.md) is not enough here: after cutting the 11 weight-four links, the 12 link-free chains have a maximum cap sum of 124, not 123. Keep the one-row slack explicitly.

## Complete local list

Use the zero-link cap row of [Halfar's checked table](https://raw.githubusercontent.com/jhalfar/superpermutations/be136d24541c5e317b04ebe11cfb0b27111df626/proofs/n7_5901/table/capD.txt). For a particular chain with `h` holes, its row count must lie between that cap and 123 minus the largest cap sum of the eleven other chains at `33-h` holes. The latter is a small integer dynamic program over hole counts. It leaves 18 local shapes, covering holes 0 through 11.

Normalize the first block of each chain to `0123456`. Exhaust every row length one through six around the weight-two orbit and every exact weight-three seam, checking physical class distinctness. This gives 79 normalized chains over the 18 shapes. Repeating the catalogue search with or without an extra cap check on every internal subinterval gives the identical literal lists.

## Assemble at weight-four links

Use another small arithmetic dynamic program to admit exactly 12 chains with 33 holes and 123 rows. At each join either try all 24 literal exact weight-four successors, or precompute the pair-compatible relative relabellings and use a bit mask. Both procedures then reject repeats against every earlier chain, not just the immediately preceding one. The direct replay uses explicit class marks. Neither run is capped.

Both procedures visit **355,385** normalized prefixes with identical depth counts. There are 2,416 prefixes of length nine and none of length ten or more. A required sequence has length twelve in these units, so it cannot exist. This excludes the sequence itself whether or not any other retained items would accompany it.

```sh
node research/dot/verify-residual17-near-max-kernel.js capD.txt
```

Use the linked pinned table; the replay checks its Git blob digest.
