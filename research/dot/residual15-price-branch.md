# Exact branch-and-bound closes two priced anchors

Scope: the cost-137 W88/V38, single-hanger, two-marker giant ring. Both mask-7 anchors treated in the [whole-cell price pass](residual15-cell-prices.md) are now excluded. This excludes individual anchor setups, not the triple itself.

After replaying the original price certificate, use its pruned local patterns. Represent each interface by a domain of mutually agreed signatures, including a wildcard for unrecorded signatures. Each cell can choose one known whole pattern at its recorded tier, or take the escape and choose its interface signatures independently at the first incomplete tier's cost.

The search uses only exact integer prices. Conditional on the current domains, each cell's cheapest priced option bounds its contribution. If their sum exceeds the row budget, close the branch. A local option is impossible when its additional priced cost exceeds the entire remaining allowance. The same argument applies to an interface signature: the two neighboring cells are distinct, so add both endpoints' conditional cost penalties before comparing with the allowance. A signature unsupported at either end is impossible even without the budget. Integer min-marginal price updates only propose prices; every bound is recomputed by taking the actual minima.

The branch alternatives partition the relaxed choices: escape versus known pattern, or a split of one interface's allowable signatures. A leaf closes only on a missing necessary support or a budget contradiction. A successful relaxation, a search limit or a timeout is never a proof. No connectivity assumption is needed for the exclusions, because every actual ring would satisfy this weaker system.

| Mask 7, markers (0,6), borrow 1345620 | Nodes | Closed leaves |
|---|---:|---:|
| anchor starts 1345620, length 3 | 11 | 6 |
| anchor starts 2134560, length 4 | 17 | 9 |

Each can be replayed from zero search prices. The independent synthetic control brute-forces all interface choices on 80 small instances; the exact branch checker agrees on all 33 infeasible and 47 feasible inputs.

## Replay

Regenerate `rows.jsonl` and `atlas.jsonl` for the named anchor using [the previous replay](residual15-cell-prices.md#replay), then run:

```sh
python3 research/dot/verify-residual15-price-branch.py \
  rows.jsonl atlas.jsonl research/dot/residual15-price-1345620-3.txt 40
python3 research/dot/verify-residual15-price-branch-control.py
```

Use the matching `residual15-price-2134560-4.txt` for the second anchor. The first command should return `unsat` and the listed leaf count. Only a complete branch replay certifies that the anchor cannot fit in 120 rows.
