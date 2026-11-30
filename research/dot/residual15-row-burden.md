# Two-symbol giant-ring survivors: literal row and seam audit

This refines [the 120-row segment-cover test](residual15-two-symbol-cover.md) in the cost-137 W88/V38 giant-ring subcase. We start from the 4,630 surviving triples (exact owned mask, two permitted final symbols, fixed borrowed phase). The target remains a single 639-block ring with exactly 120 weight-3 joins. The borrowed phase may end in any symbol. This still relaxes the actual borrowed-slot geometry.

## Concrete rows and seams

Enumerate every nonempty literal path of up to six consecutive weight-2 blocks in the retained phase graph. A longer path would wind around the six-entry orbit and repeat a class. A ring's rows must appear in this enumeration; the ring has a weight-3 seam before and after each row. An edge between rows requires an allowed weight-3 join from the first row's last block to the second row's first block and disjoint sets of circular classes. Repeatedly delete rows with no remaining predecessor or successor. If no remaining row covers some class, the case is impossible.

This is a necessary test, not a proof that the remaining rows are globally compatible. In particular, it does not require distinct rows on the same directed cycle to be disjoint unless they are adjacent.

## Budget from disjoint segment groups

Take the segment-cover matching witness as a collection of disjoint groups of segments: one group for each mandatory segment, one two-segment group for each matching edge, and no group for unmatched, optional segments. Assign each one-phase class to its mandatory group. Assign a two-phase class to a group if both its possible segments are the two members of that group. These are the group's required classes. The matching guarantees that every group has at least one required class.

For each group, the concrete rows of its segments induce masks of the required classes they cover. Compute the exact minimum number of rows needed to cover those keys by a subset dynamic program: for a subset S, try each row mask M intersecting S and use 1 + d(S without M). Ignore compatibility and duplicate classes in this DP, so it is a lower bound. A real row cannot contribute to two groups, and the sum of the group bounds must be at most 120.

When forcing one row, reserve it and recompute the bound for the remaining keys in its group. If it is outside the groups, add one row without reducing any bound. A row that would force the total above 120 is impossible. Iterate these deletions together with seam support. Project only surviving concrete rows and adjacent row pairs back onto the phase graph and rerun the class matching and cover as needed. All reductions preserve a legal ring if one exists.

On 600 synthetic small groups, both the unconstrained minimum and the bound with a row forced were checked against exhaustive subset enumeration.

## Result

| Outcome among previous survivors | Choices |
|---|---:|
| Required class has no remaining row | 85 |
| Local row lower bound already exceeds 120 | 6 |
| Local row lower bound exceeds 120 after budget deletions and seam propagation | 46 |
| Still passes | 4,493 |

All **129** triples whose prior segment-cover lower bound was exactly 120 are excluded. Eight further exclusions start below 120. Not even this two-symbol subcase is closed, and the global playlist length bound does not change.

```sh
node research/dot/verify-residual15-row-burden.js
```

An optional zero-based mask index (0 through 10) replays just one mask.
