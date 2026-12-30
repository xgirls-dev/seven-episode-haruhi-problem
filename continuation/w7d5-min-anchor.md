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
