# Two-symbol giant rings: a direct budget on quota caps

Scope: the cost-137 W88/V38 two-symbol giant-ring branch, continuing the [quota-conflict audit](residual15-quota-cores.md). We treat 639 circular classes, one representative each, and seek a single cycle of 120 concrete rows. The physical borrowed-slot constraint is still relaxed.

## Guard budget

The disjoint row groups have established minima (d_g), including zero for the outside group. Let (L) be their sum and (k=120-L). A 120-row ring must stay at its minimum in all but at most (k) groups.

Use one Boolean guard per group: a true guard caps the group at its minimum. Assert that at least the number of groups minus (k) guards are true. This places the budget on roughly 120 guard variables, not on thousands of concrete row choices. Keep the exact class-cover equations, group minima and the selected predecessor/successor implications from the quota-conflict model. A redundant shortcut for a capped one-row group is to forbid every option that omits a class that can appear only in that group. A real ring survives every one of these conditions, so UNSAT excludes it.

This is weaker than bounding the actual row count. An exceptional group can spend more than one row, and selected predecessors and successors need not form a consistent cycle cover.

## Full and sampled results

| Final (L) | Spare rows (k) | Coverage | UNSAT |
|---|---:|---|---:|
| 116 | 4 | All 415 surviving triples | 415 |
| 115 | 5 | 38 triples from masks 0 through 5 | 38 |

The exact sample keys (zero-based mask, two symbols, borrowed entry) are in [the replay data](residual15-guard-budget.json). This leaves 3,463 previously surviving triples not excluded by the full audit and its recorded sample. There is no global length improvement.

The checker agreed with exhaustive row selection on 180 independent small instances (40 satisfiable, 140 infeasible). The earlier conflict-based program also excluded the first eight cases of mask 0 independently of the direct guard-cardinality search.

## Where the relaxation stops deciding the question

For mask 0, symbols 2 and 6, borrowed entry `4012356`, and (L=108), there is a concrete **relaxed selection** of 148 rows with nine exceptional groups. It covers every class once and every row has a selected candidate at each end. It exceeds the real budget, and its selected-row graph does not even have a cycle cover: the maximum successor matching has size 141. The row indices are recorded in the replay data. This is a counterexample to extrapolating the guard relaxation to all remaining triples, not a ring witness.

## Reproduce

Requires Node and the Z3 native library (`libz3.so.4` on Linux).

```sh
HARUHI_DUMP_BOUND=116 node research/dot/verify-residual15-one-spare.js \
  | python3 research/dot/verify-residual15-guard-budget.py - 30
```

Use the enumerator's optional zero-based mask argument to shard the replay. For the sample, use bound 115 and filter to the listed keys for that mask. For the relaxed selection, use bound 108 on mask 0 and find the exact symbol/borrow key. Indices in the data file are zero-based within that record's `rows` list. A timeout or a satisfiable relaxation does not exclude a candidate.
