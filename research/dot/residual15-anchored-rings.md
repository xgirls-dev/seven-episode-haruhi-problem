# Fixing the borrowed row in the two-symbol giant ring

Scope: the cost-137 W88/V38 single-hanger branch. The [literal attachment rule](residual15-literal-slot.md) leaves 931 loose triples at group bounds 107 through 111. Each triple still permits one or more concrete non-singleton rows containing the borrowed entry.

## Anchored necessary conditions

For each allowable borrowed row, fix it. Remove every other row sharing any circular class with it. A genuine single cycle through the borrowed row then lies in its strongly connected component of the surviving seam graph. If the component misses a required class, that particular borrowed row cannot work. A triple is excluded only after **every** allowable borrowed row fails.

Also propagate those choices that exact coverage forces: a class with one possible row fixes that row, and a fixed row with a single remaining predecessor or successor fixes that neighbor. Fixing a row removes rows sharing any of its classes. Repeat the component test after pruning. These implications preserve every single cycle through the fixed row.

Finally project the surviving rows back to weight-2 segments. Every actual row lies in one segment; singly represented classes require theirs, and a matching of remaining two-option classes gives disjoint required pairs of segments. Recompute the group row-count lower bound by the same subset DP as in the [earlier row audit](residual15-row-burden.md), using only the surviving concrete rows.

## Result

| Prior group bound | Triples tested | Borrowed rows tested | Rows excluded | Triples excluded |
|---|---:|---:|---:|---:|
| 107 | 30 | 59 | 16 | 0 |
| 108 | 275 | 2,613 | 660 | 1 |
| 109 | 621 | 5,954 | 1,525 | 4 |
| 110 | 2 | 3 | 0 | 0 |
| 111 | 3 | 3 | 0 | 0 |
| **Total** | **931** | **8,632** | **2,201** | **5** |

All exclusions came from the initial anchored component test. Forced choices removed 9,467 more row occurrences across the surviving branches, but neither that propagation nor the refreshed row bounds excluded another branch. The five keys are in [the replay data](residual15-anchored-rings.json).

The 22 unresolved six-spare triples were checked separately: 13 of 346 anchor choices fail, but every triple has at least one surviving anchor. Thus **948** two-symbol triples remain, counting those 22. No known playlist-length bound changes.

Validation: a literal-cycle brute-force control on 420 small graphs found 163 ring witnesses through the fixed row; the fixed-row propagation retained all 163. It rejected 230 of the 257 no-ring controls.

## Reproduce and continue

```sh
HARUHI_ANCHOR_SCREEN=1 node research/dot/verify-residual15-one-spare.js
```

To send the higher-bound loose branches of one mask to the exact endpoint model:

```sh
HARUHI_ANCHOR_SCREEN=1 HARUHI_ANCHOR_DUMP=1 \
  node research/dot/verify-residual15-one-spare.js 4 >/dev/null 2>rows.jsonl
python3 research/dot/verify-residual15-endpoint-cycle.py rows.jsonl 25
```

The export includes fixed-row conditions. Of the six highest-bound exported loose branches, the cap relaxation returned one selection and timed out on five; a selection is not a ring. Two exact endpoint probes timed out before finding a cycle cover.

One further valid constraint: delete the two allowed final symbols from each word and keep the circular order of the five remaining symbols. A weight-2 row stays in one such cell. A weight-3 seam that changes the final symbol also stays in its cell: the changed markers are two of the three letters moved, so only the third unmatched letter remains, on the same circular order. Cross-cell seams must therefore retain the final symbol. A single cycle must enter and leave every nonempty cell. The initial exact endpoint probe with these cuts also timed out; no extra exclusion is claimed.
