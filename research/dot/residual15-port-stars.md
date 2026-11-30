# Row-budget constraints from neighborhoods of cell ports

Scope: the cost-137 W88/V38 single-hanger giant ring with two permitted final symbols. The ring has exactly 120 rows. This is a restricted-case exclusion, not an improved global length bound.

## Necessary budget constraints

Use the literal anchored row graph and the 24 cells from the [six-spare certificate](residual15-cell-ports.md). For a cell with certified local row lower bound (b), enumerate all exact crossing-port sets at each complete tier, starting at (b). Stop before the first incomplete tier. If tiers 0 through (h-1) beyond (b) were enumerated, any true ring either uses a recorded pattern or spends at least (h) extra rows there. A missing or incomplete minimum atlas has (h=0). A certified infeasible cell or an already excessive sum can be rejected without a port test.

For one center cell and one recorded pattern, each neighbor must match its literal seam set on their interface. Look up the least tier of the neighbor that can do this, or use its escape threshold (h) if no complete tier matches. This gives one vector of componentwise demands on the extra row counts. Include the center's escape vector, which makes no demand on neighbors. The real ring must dominate at least one vector. A vector dominated by another can be discarded within the same matching interface, or after the interface has been joined.

At two adjacent centers, combine their vectors only when their recorded patterns agree on the shared interface. If either is at or beyond its escape threshold, that center's pattern is unconstrained. At three centers in a length-two path, require the middle pattern to agree with both outer patterns simultaneously. A center outside its complete tiers again escapes; when the middle escapes, impose no extra three-center constraint, while retaining all one- and two-center constraints. Combine demands on the same cell by maximum, not by addition. Peripheral neighbors need only match the individual interface projections, so this deliberately remains a relaxation.

To minimize the required extra rows simultaneously over all neighborhoods, use Boolean threshold variables chained within each cell. Require domination of at least one vector for each neighborhood and minimize the number of true thresholds. Their count never exceeds the actual number of extra rows. This method does not use a relaxed solution as a ring witness.

## Result and replay

In mask 4, borrow `5624013` with markers `(3,6)` and the lone surviving anchor `1562403,5624013` requires at least 121 rows. The corresponding bounds from one, two, and three centers are 116, 119, and 121. The other mask-4 borrow `6524013` remains at the 120-row threshold. This excludes one full triple, leaving 925. No unrestricted bound changes.

```sh
HARUHI_ANCHOR_SCREEN=1 HARUHI_ANCHOR_DUMP=1 \
  node research/dot/verify-residual15-one-spare.js 4 >anchor-audit.json 2>rows.jsonl
HARUHI_PORT_TIERS=2 node research/dot/verify-residual15-tier-ports.js rows.jsonl 350000 >tiers.jsonl
python3 research/dot/verify-residual15-port-stars.py rows.jsonl tiers.jsonl
HARUHI_STAR_DEFAULT=1 python3 research/dot/verify-residual15-port-stars.py rows.jsonl tiers.jsonl
python3 research/dot/verify-residual15-port-stars-control.py
```

The exported records are `[mask, markers, borrow, anchor, sum of local minima, number of disjoint minimum conflicts, extra rows from one-center constraints, bound from one center, bound from two centers, bound from three centers, one-center frontier size]`. The last Python command compares the relaxation with exhaustive seam assignments on 160 small controls. Its bounds equal the exact interface optimum on 142, 151 and 158 cases respectively and never exceed it.
