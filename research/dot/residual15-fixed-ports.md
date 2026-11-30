# Closing the other mask-4 anchor at the 120-row threshold

This is the same restricted cost-137 W88/V38, single-hanger, two-marker giant-ring branch as the [three-cell cut](residual15-port-stars.md). This replay concerns mask 4, markers (3,6), borrow `6524013` and its only surviving anchored row `1652403,6524013`.

The [adjacent-center relaxation](residual15-port-stars.md) already forces at least nine extra rows above the 111 summed local minimums. Enumerate all assignments of the chained tier thresholds with at most nine true thresholds. Both Z3 engines enumerate the same 18 assignments, each with exactly nine true thresholds. For any genuine 120-row ring the actual extra count in every cell must equal its clipped threshold count: each actual count is at least its clip and both totals equal nine. Thus we can work at *exact* row counts, not with the union of all tiers up to a cap.

For each assignment use each complete exact-tier port atlas as the cell's domain. A cell without a complete atlas at the allocated tier is left unconstrained, including cell `02154` at +3. No incomplete pattern list is used as an exclusion. Repeatedly filter a constrained cell's full port patterns to those with support on each constrained neighboring interface. A real ring's local patterns match each other across every literal interface and survive every deletion by induction. An empty domain therefore proves impossibility even with the other cells relaxed.

All 18 assignments reach an empty domain. This excludes the whole triple and leaves 924 in the two-marker branch. No unrestricted length bound changes.

## Replay

```sh
HARUHI_ANCHOR_SCREEN=1 HARUHI_ANCHOR_DUMP=1 \
  node research/dot/verify-residual15-one-spare.js 4 >audit.log 2>rows4.jsonl
python3 -c 'import json,sys; sys.stdout.writelines(l for l in sys.stdin if json.loads(l)["borrow"]=="6524013")' <rows4.jsonl >rows.jsonl
HARUHI_PORT_TIERS=2 node research/dot/verify-residual15-tier-ports.js rows.jsonl 350000 >atlas.jsonl
python3 research/dot/verify-residual15-fixed-ports.py rows.jsonl atlas.jsonl
python3 research/dot/verify-residual15-fixed-ports-control.py
```

The [replay log](residual15-fixed-ports.json) lists every allocation, the first contradictory interface, relaxed cells, and the numbers of patterns before and at rejection. The second engine and the first agree on the exact set of allocations.
