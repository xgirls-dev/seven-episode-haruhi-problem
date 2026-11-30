# Closing the six-spare layer with exact cell ports

Scope: cost-137 W88/V38, the single-hanger giant-ring branch with two permitted final symbols. A ring must cover 639 circular classes once each in 120 rows. The [six-spare audit](residual15-literal-slot.md) initially left 22 triples unresolved. This audit excludes all 22.

## Cells and physical ports

Delete the two permitted final symbols and keep the circular order of the other five. The 24 resulting cells each have a well-defined parity because a rotation of five symbols is even. A weight-2 row stays in one cell. An exact weight-3 seam changes cells only by swapping adjacent unmarked symbols while preserving its final symbol, so cross-cell seams flip parity.

There is at most one crossing successor for each literal end phase and at most one crossing predecessor for each literal start phase. In fact, from a block entry `abcdefs` the seam must go to `cdefbas` to change cells: the equal-marker alternative leaves the unmarked order unchanged. This formula is injective on the possible end phases. A crossing port is identified by the ordered pair of literal phases, not merely by a cell or by a rotation class.

## Independent local searches and a row-budget cut

Fix a legal borrowed row as in the [anchor audit](residual15-anchored-rings.md). Inside each cell, exhaustively choose rows covering each required class exactly once, honoring any already fixed rows and the existing group minima in that cell. Start at the larger of the group minima sum and the class-count bound from rows of length at most six. For a fixed row selection, enumerate assignments of distinct internal successors and allowed exterior ports. Internal cycles are forbidden, and exterior incoming and outgoing endpoints cannot repeat an outside class in the same direction. Ignore whether the other cells can supply their assigned ports. Thus a true ring restricts to a feasible collection of local paths in every cell.

The first feasible row count is that cell's minimum for this relaxation. Enumerate all port patterns at that minimum. If two adjacent cells have no common projection of their patterns on the exact interface between them, at least one needs an extra row in any ring. A matching of conflict edges gives disjoint unavoidable extra rows. The sum of the cell minima plus the matching size is a lower bound for the full ring. Incomplete pattern enumerations are not used to claim a conflict.

The anchor audit supplied 333 remaining anchors across the 22 triples. The local minima alone exceed 120 for 45 anchors; minima plus disjoint conflicts exceed 120 for 321 anchors, including those 45. This fully excludes 15 triples.

## Exact interface agreement at the tight bound

The other seven triples have only 12 anchors left. Each has the lower bound exactly 120. Thus every matched pair must put one cell at its local minimum and the other one row above it, and all unmatched cells must be at their minima. There is no slack elsewhere.

Use a single Boolean variable for each literal crossing seam. Every cell selected to stay at its minimum must realize one of its complete minimum port patterns. The above-minimum cells are relaxed: they can use any ports that satisfy the following necessary conditions. Each cell has matching counts of incoming and outgoing crossings and at least one of each. Across all cells, a circular class can supply at most one crossing predecessor and successor, and both must use the same phase when both occur. The quotient on cells must be connected, checked by a lazy exit cut if needed. A true ring satisfies the relaxation.

All 12 formulas are unsatisfiable, in both the finite-domain and default Z3 solvers. No witness or timeout is used as an exclusion. The independent local enumerator matched the exact minimum and complete port patterns from brute force on 220 synthetic small cells (198 feasible, 22 infeasible).

**The six-spare layer is closed.** There are 926 other two-symbol triples left. The unrestricted giant ring and overall playlist-length bound are unchanged. The [keyed results](residual15-cell-ports.json) list the exact cases and the anchors that reached the stitching step.

## Replay

The former timeout keys remain in `residual15-six-spare-open.json` as the input list. Loop below over masks 3, 5 and 9:

```sh
HARUHI_ANCHOR_SCREEN=1 HARUHI_ANCHOR_SIX=1 HARUHI_ANCHOR_DUMP=1 \
  node research/dot/verify-residual15-one-spare.js 5 >/dev/null 2>rows.jsonl
node research/dot/verify-residual15-cell-ports.js rows.jsonl 500000 >ports.jsonl
python3 research/dot/verify-residual15-cell-stitch.py rows.jsonl ports.jsonl 15
```

The last script uses the native Z3 library (`libz3.so.4`). Every exported anchor should finish as `row-bound` or `unsat`. Any timeout, incomplete case, or exported `port-selection` is not an exclusion.
