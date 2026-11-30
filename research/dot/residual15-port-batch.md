# Bounded batch of port-budget checks

Scope is the cost-137 W88/V38, two-marker, single-hanger giant ring. This batch excludes **individual anchored rows**, not whole triples.

The [keyed run](residual15-port-batch.json) covers all surviving anchored rows for three selected triples at original lower bound 109, and the three anchored rows for the two remaining mask-2 triples at original lower bound 110 or 111. At each anchor, first check the minimum-port lower bound. If it does not exceed 120, enumerate with a 220,000 search cap and up to two additional exact tiers, then try at most 60 learned cap cuts and eight seconds of budget solving per anchor. Each negative solver result is replayed separately, with every learned cut revalidated.

| Mask | Markers | Borrow or group | Anchors | Excluded |
|---|---|---|---:|---:|
| 7 | 0, 6 | 1345620 | 10 | 1 |
| 8 | 0, 6 | 1356240 | 16 | 5 |
| 8 | 0, 6 | 1536420 | 14 | 3 |
| 2 | 4, 6 | 5601234 and 6501234 | 3 | 0 |

Seven exclusions use the threshold solver and two use the row lower bound directly. The other 34 runs were inconclusive: 32 hit the cut limit and two admitted a relaxed assignment. Neither is a witness. Three of the nine anchored-row exclusions had already been seen in exploratory screening, so the larger pilot adds six. The number of surviving triples stays at 923 and no unrestricted length bound changes.

## Replay

To export every remaining anchor for the two mask-8 triples:

```sh
HARUHI_ANCHOR_SCREEN=1 HARUHI_ANCHOR_DUMP=1 \
HARUHI_ANCHOR_DUMP_KEYS=0:6:1356240,0:6:1536420 \
  node research/dot/verify-residual15-one-spare.js 8 >audit.log 2>rows8.jsonl
```

For mask 7 use key `0:6:1345620`. Filter the resulting JSONL on the exact borrow, symbols, and full anchor sequence listed in the keyed run. For a row-lower exclusion run the tier generator with cap 220000 and default minimum-only mode and add the output's local row sum to its number of disjoint minimum conflicts. For a solver exclusion, run the generator with that cap and `HARUHI_PORT_TIERS=2`. Save the row's `cuts` list as a JSON object with a single field `cuts` and supply it as the last argument to the [cut replay](residual15-port-cuts.md). Empty cuts mean the initial adjacent-center demands alone are infeasible.
