# All three-run orders: more local exclusions, no terminal phase eliminated

The [CBA rule](residual15-three-run.md) was a single way to reorder
three consecutive runs. Now allow any order of up to three runs,
without reversing the contents of a run. The two-row test excludes
5,055 contexts, 4,012 more than the CBA rule. But every terminal
phase still has a compatible two-row context passing the test.
This does not close the dear-suffix branch at cost 137 or exclude
a new playlist length.

## Exact computation

Use the same two-row domain, physical class disjointness and fixed
anchor as before. For each block list, split at every one- or
two-cut choice. Beyond the original ABC, the cases BCA and CAB
are just swaps of two runs with one cut. The other cases are ACB,
BAC and CBA. Each candidate changes only the joins at the cuts
and at the anchor. For each possible new first block, store the
best saving at the internal joins. Then for each actual anchor,
include the cost of its new join to each such first block.
This checks all cuts once per block list, not once per anchor.

| Between the retained rows | Anchor weight | Tested | Shortened | Not shortened by CBA |
|---:|---:|---:|---:|---:|
| 3 | 2 | 43,937 | 0 | 0 |
| 3 | 3 | 229,304 | 0 | 0 |
| 3 | 4 | 1,126,296 | 582 | 399 |
| 4 | 2 | 238,670 | 0 | 0 |
| 4 | 3 | 1,255,754 | 444 | 444 |
| 4 | 4 | 6,045,437 | 4,029 | 3,169 |
| **Total** | | **8,939,398** | **5,055** | **4,012** |

All one-row controls agree with the twelve cut-based shortenings
already verified by the arbitrary fixed-phase reorder. For the
two-row runs the checker independently spells both strings for each
positive context and checks their block rotations and relative
length. It also cross-checks the optimal saving against direct
enumeration on 1,105 deterministic samples.

## Limits

For each of the six normalized suffix templates, mark each possible
terminal retained phase that has at least one distinct-class,
anchored two-row context that the test does not shorten. The counts
are 87, 87, 107, 103, 87 and 103: all 574 terminal phases survive this
projection. Even requiring two full retained rows with an incoming
seam of weight 3 or 4, the corresponding surviving counts are
53, 53, 85, 79, 53 and 76.

A locally surviving context need not extend to a complete kernel
or a full playlist. This is a test to use during such a search,
not evidence that any of the four unexcluded lengths is attainable.

```sh
g++ -O3 -std=c++17 verify-residual15-all-three-runs.cc -o all-three-runs
./all-three-runs
```
