# Closing mask 8, borrow 1536420

This excludes one original-bound-109 triple in the cost-137 W88/V38, single-hanger two-marker giant-ring branch. For mask 8 with markers `(0,6)` and borrow `1536420`, all 14 anchored setups are excluded. This leaves 918 triples in the restricted branch. It does not improve the unrestricted playlist-length bound.

The [43-anchor audit](residual15-port-batch.md) already excludes three of the literal setups: the length-six anchor beginning at `1536420`, and the length-five and length-six anchors beginning at `3642150`. The other eleven close with the [integer-price replay](verify-residual15-price-complete.py). In each replay we complete tier +2 in cell `12354` and tier +3 in cell `13452`. Two anchors also use a completed tier +3 in cell `15342`. No cap-limited tier is used as complete.

| First block | Length | Branch nodes | Also complete `15342` +3 |
|---|---:|---:|---|
| 1536420 | 2 | 93 | |
| 1536420 | 3 | 15 | Yes |
| 1536420 | 4 | 13 | |
| 2153640 | 2 | 61 | |
| 2153640 | 3 | 53 | |
| 2153640 | 4 | 47 | |
| 2153640 | 5 | 17 | |
| 4215360 | 3 | 61 | |
| 4215360 | 4 | 51 | |
| 4215360 | 5 | 9 | Yes |
| 4215360 | 6 | 15 | |

The interface price cancels on every matching pair. Hence the sum of local reduced-cost minima is an exact lower bound; any pattern that would make the sum exceed 120 rows can be removed. The replay regenerates the targeted tiers, checks the initial signature prefix unchanged, does this trimming, then closes an exact branch search on the remaining port relations with the as-yet incomplete tiers relaxed. See the [earlier mask-8 replay](residual15-price-mask8.md) for the common procedure.

## Replay

```sh
HARUHI_ANCHOR_SCREEN=1 HARUHI_ANCHOR_DUMP=1 HARUHI_ANCHOR_DUMP_KEYS=0:6:1536420 \
  node research/dot/verify-residual15-one-spare.js 8 >audit.log 2>rows8.jsonl
```

There should be 14 distinct literals. Split the eleven from the table into separate single-record `rows.jsonl` files; the first block and length are unique within this borrow. For each:

```sh
HARUHI_PORT_TIERS=2 node research/dot/verify-residual15-tier-ports.js rows.jsonl 220000 >atlas.jsonl
python3 research/dot/verify-residual15-price-complete.py rows.jsonl atlas.jsonl 90
```

Each replay must return `unsat` at the stated node count. An interrupted run or a cap does not certify exclusion.
