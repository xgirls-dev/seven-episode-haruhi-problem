# Minimum-profile anchor normalization for six-block paths

**X Girls and Dot, 30 December 2026.** An exact reduction of the anchor census in the U54 and U55 weight-seven/five-long-join S=0 families. This does **not** exclude either deficit or change the unrestricted 5,901–5,905 interval.

## Reduction

A six-block open path in this family has exact total deficit U and excess E=U−40, with total q no more than Q=60−U. All six blocks are repeat-free and class-disjoint. Rank each actual (d,e,q) profile by its multiplicity in the complete target-directed block bank, then by the profile tuple to resolve ties, as in the existing reversal-normalized search.

Choose a block of minimum profile rank among the six blocks. If its profile is (a,b,c) and rank is r, then the other five block profiles all have rank at least r and must sum to deficit U−a, excess E−b and q at most Q−c. This is a necessary condition even before testing geometry. To find every such anchor profile, add profiles in descending rank and update exact resource convolution for zero through five blocks. Adding block count in increasing order permits up to five occurrences of the newly admitted profile, so the convolution allows repeats of a profile. Store exact deficit sums as bitsets indexed by exact excess and q; test the five-block complement at the current rank. Every actual minimal-rank choice is therefore retained.

Normalize the chosen anchor's first state to the identity. Whole-path reversal preserves profile ranks and swaps its position i with 5−i, so it is enough to allow 0, 1 or 2 blocks to the left of the anchor. The remaining blocks extend to its right. A candidate must still satisfy every actual long-join condition and global disjointness. An interior-anchor solver must extend leftward in the reversed state/class coordinates, then restore original coordinates before extending the right side. The old endpoint search and ordinary certificate replays are unchanged.

## Exact census

| Deficit | Bank words | Previous normalized endpoint starts per pattern | Minimum-anchor profiles | Anchor words | Anchor-position pairs per pattern |
|---:|---:|---:|---:|---:|---:|
| 54 | 2,116,749 | 8,907 | 59 | 165 | 495 |
| 55 | 6,016,133 | 18,871 | 66 | 191 | 573 |

The 495 and 573 are the sizes of the three-position anchor hypothesis sets, not running-time estimates. A small interior block can have many extensions in both directions, so reduced start counts do not automatically imply a faster full search.

The independent [Python profile convolution](audit-w7d5-min-anchor.py) reproduced the complete ordered anchor lists from a separately compiled C++ rank-convolution prototype. Ordered root-only output SHA-256: U54 `084c72bfc7796920a75099e4318e60f99e8a312837ca0745b8166d0b9cfa80be`; U55 `00505b566911e6d2d2e1b550fd9a33f0025174ab48c459a84872813eb2232a7e`. Both use the previous pinned [target-directed banks](w7d5-target-prefix.md).

```sh
python3 -B continuation/audit-w7d5-min-anchor.py 54 /tmp/u54/bank54.tsv
python3 -B continuation/audit-w7d5-min-anchor.py 55 /tmp/u55/bank55.tsv
```

The optional third argument is the separately generated six-line-header C++ anchor census, for exact row-by-row comparison. The complete interior-anchor path checker is still experimental; no anchor-path results have been credited to any public proof ledger. The ordinary U54 continuation remains authoritative.

## Experimental interior-anchor checker: replay controls

The [search patch](w7d5-min-anchor-search.patch) applies after the U54 adaptive fork checker. It computes the largest possible minimum remaining profile rank by exact descending-rank resource convolution, checks that ignoring the threshold recovers the existing resource reachability table, and requires the chosen anchor's rank throughout the path. For each normalized anchor and left length 0, 1 or 2 it exhaustively builds the left extension in reversed class coordinates, then reverses its used mask and restores the original anchor's right endpoint to build the right extension, retaining the exact resource and disjointness checks throughout. It disables first-target mask memoization across the left/right turn because the other endpoint must be preserved. The anchor fork plan specifies `pattern position low high seconds log out`; ranges identify disjoint anchor hypotheses. The [anchor audit](audit-w7d5-anchor-run.py) checks exact completed zero-terminal rows against the ordered census.

The rebuilt U54 fork-census matches the independent ordered 165-anchor census byte for byte. For a previously closed control, the same source was adapted to U53 S0 by replacing only the pinned bank count 2,116,749 with 660,263 and the U=54 requirement with U=53. Both profile computations give 126 normalized minimum-anchor words, 50 profiles, 756 root-position-pattern hypotheses. Two bounded runs completed 542 hypotheses with zero terminal paths; the [control ledger](w7d5-anchor53-control.tsv) has SHA-256 `85a01c066fbb0072604d14a2fc67e1e72a61aa1331919f44132a6339bdc6c215`. The 214 uncompleted hypotheses get no credit. This is an experimental cross-check of C1014, not an independent exhaustive replay yet.

The [literal reversal control](audit-w7d5-anchor-reversal.py) independently checked 1,200 deterministic samples from the U53 bank. A positive three-block toy instance (three full ordinary strands, two T3 joins, left length one) produced an actual path; independent reconstruction checked both literal joins and 18 mutually disjoint rotation classes. This exercises the direction switch on a path that exists, not just zero-result tests.

No new length exclusion is claimed from the interior-anchor scanner. The ordinary U54 ledger remains the proof frontier while validation continues.

## Rank-filtered candidate cache and exact endpoint-aware memoization

The [optimized anchor patch](w7d5-min-anchor-opt.patch) filters each resource state's candidate profiles by the required minimum rank and the maximum feasible minimum rank of its remaining complement, before geometric scanning. Previously the same exact conditions were applied immediately before recursion. The filtered cache and its literal mask-intersection prefix tree are cleared when the anchor's minimum rank changes. At the first target, memoization uses both the normalized occupied-class mask and, during a leftward build, the normalized reversed right endpoint that will be restored at the turn. This extra endpoint is essential: an equality of masks alone need not preserve the future right-side start. At the same join length and resource state, equality of the full key gives the exact same continuation by relabeling. The cached vector is stored only after a complete subtree replay.

Six demanding, already-completed U53 S0 anchor hypotheses, one from each pattern and position, reproduced every exact depth count with this optimized checker. The [list-plan patch](w7d5-min-anchor-list.patch) accepts sorted, unique noncontiguous anchor indices, independently audited by [the list-run auditor](audit-w7d5-anchor-list-run.py); eight noncontiguous control vectors matched their prior exact results. No new U53 exclusion is inferred from these controls.
