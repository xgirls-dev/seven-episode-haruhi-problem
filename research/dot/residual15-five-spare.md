# Five spare rows and a compressed endpoint model

Scope: cost 137, W88/V38, the two-symbol giant-ring branch. A real ring has 120 rows and covers 639 circular classes exactly once. The physical borrowed-slot constraint is not applied here.

## Full five-spare audit

The [direct guard budget](residual15-guard-budget.md) excludes all **960** triples whose final group lower bound is 115. This includes the 38 sample cases already recorded there. The other 922 exclusions are new. There are 2,541 two-symbol triples not excluded by the accumulated audits. No playlist-length bound changes.

| Zero-based mask | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Excluded at bound 115 | 79 | 154 | 85 | 209 | 79 | 190 | 0 | 0 | 0 | 90 | 74 |

```sh
HARUHI_DUMP_BOUND=115 node research/dot/verify-residual15-one-spare.js \
  | python3 research/dot/verify-residual15-guard-budget.py - 30
```

The optional mask index on the enumerator shards the replay.

## Exact counts and distinct joins

For a stronger test, use one Boolean per concrete row and one per **physical endpoint pair** for the possible weight-3 seams. A row activates its start and end. The class-cover equations permit at most one selected row with a given start or end: otherwise two rows would repeat that circular class. Thus a selected end requires exactly one assigned seam out, and a selected start requires exactly one assigned seam in. Set the number of assigned seams to 120. This also sets the number of selected rows to 120.

A projected seam could match the endpoints of a concrete row pair that the audited graph did not allow. If a model uses such a seam, forbid that joint choice of both rows and that seam. A cycle on a strict subset of the chosen rows can also be ruled out: if those rows are all chosen, at least one of their selected seams must leave their set of start endpoints. Unselected endpoints cannot receive seams, so this cut does not forbid a real ring. Repeat with the new cuts until a verified single cycle appears, the model is unsatisfiable, or the solver times out.

The model agreed with exhaustive single-cycle search on 180 small synthetic tests (141 rings, 39 no-ring instances). It also independently rejected one known five-spare case. On the loose mask-0 case with symbols 2/6 and borrowed entry `4012356`, the compression reduces the 67,462 concrete row-to-row joins to 2,999 physical endpoint pairs. The 40-second run timed out before finding a cycle cover. The timeout does not exclude that case. No ring was found.

For the loose probe, use the output record for mask 0, bound 108, symbols 2/6, borrowed `4012356`:

```sh
HARUHI_DUMP_BOUND=108 node research/dot/verify-residual15-one-spare.js 0 \
  | python3 -c 'import json,sys; [sys.stdout.write(l) for l in sys.stdin if (lambda d: d["symbols"]==[2,6] and d["borrow"]=="4012356")(json.loads(l))]' \
  | python3 research/dot/verify-residual15-endpoint-cycle.py - 40
```

Both checkers use the Z3 native library (`libz3.so.4`).
