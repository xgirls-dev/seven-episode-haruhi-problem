# Learning necessary row-budget cuts from literal port support

Scope: cost-137 W88/V38, single-hanger, two-marker giant ring. Only one triple is proved excluded here. No unrestricted length bound changes.

The [previous exact-tier replay](residual15-fixed-ports.md) used a tight row budget. Here the budget can have slack. For each cell, collect the complete exact-tier tables starting at its certified local minimum. Let h be the number of consecutive complete tiers. A genuine ring clips each cell's extra row spend at h. These clipped spends obey every adjacent-center demand and sum to at most the available extra rows.

At a tentative clipped allocation, relax cells at h and constrain the others to the **union** of their port patterns from tier zero through their allocated cap. If the cumulative domains propagate to an empty domain, the corresponding set of caps is impossible. This remains true after removing any caps for which the same contradiction still propagates. For the resulting collection of caps (cell p, spend at most k), impose the clause that at least one of those cells spends k+1 or more. Every cut in the supplied file is independently rechecked by propagation before it is fed to the solver. Passing propagation is not a ring witness.

The surviving mask-2 triple (markers 3 and 6, borrow `4560123`) has one anchored row, `2456013,4560123`. Its local minima sum to 112. Ten validated cap clauses together with the adjacent-center demands make the eight-extra-row budget infeasible in both Z3 engines. This closes that triple and leaves 923 in the two-marker branch.

## Replay

```sh
HARUHI_ANCHOR_SCREEN=1 HARUHI_ANCHOR_DUMP=1 \
  node research/dot/verify-residual15-one-spare.js 2 >audit.log 2>rows2.jsonl
python3 -c 'import json,sys; sys.stdout.writelines(l for l in sys.stdin if json.loads(l)["borrow"]=="4560123" and json.loads(l)["symbols"]==[3,6])' <rows2.jsonl >rows.jsonl
HARUHI_PORT_TIERS=2 node research/dot/verify-residual15-tier-ports.js rows.jsonl 350000 >atlas.jsonl
python3 research/dot/verify-residual15-port-cuts.py rows.jsonl atlas.jsonl 25 100 research/dot/residual15-port-cuts.json
HARUHI_LAZY_DEFAULT=1 python3 research/dot/verify-residual15-port-cuts.py rows.jsonl atlas.jsonl 25 100 research/dot/residual15-port-cuts.json
```

The last argument supplies the cut list for deterministic replay. Without it the solver searches for cap contradictions under the supplied time and cut limits; neither a limit nor a feasible relaxed allocation is evidence of exclusion.
