# Closing mask 8, borrow 1356240

Scope: cost-137 W88/V38, single-hanger two-marker giant ring. Mask 8 with markers (0,6) and borrow `1356240` is excluded. This removes one original-bound-109 triple, leaving 919 two-marker triples. It does not change the unrestricted playlist-length bound.

The anchored audit gives 16 rows for this triple, and the [43-anchor audit](residual15-port-batch.md) certifies five of them. The remaining 11 are excluded by the integer-priced branch check. In three, the baseline atlas suffices. In the other eight, complete the first missing tier in cells `12354`, `13452`, and `13524`. The length-two anchor starting at `1356240` also needs completion in `14235`. The checker regenerates complete tier tables rather than treating formerly incomplete tables as exclusions.

Use the [same price cancellation and exact search](residual15-price-complete.md) as in the mask-7 proof. Trim the supplemented tables using the prices calculated on the original atlas (any new interface signature receives the old wildcard price on both sides). Every branch closes using necessary support or the integer row budget.

| First block | Length | Branch nodes |
|---|---:|---:|
| 1356240 | 2 | 19 |
| 1356240 | 3 | 3 |
| 1356240 | 4 | 39 |
| 2413560 | 3 | 19 |
| 2413560 | 4 | 1 |
| 2413560 | 5 | 3 |
| 2413560 | 6 | 35 |
| 4135620 | 2 | 15 |
| 4135620 | 3 | 1 |
| 4135620 | 4 | 3 |
| 4135620 | 5 | 33 |

## Replay

```sh
HARUHI_ANCHOR_SCREEN=1 HARUHI_ANCHOR_DUMP=1 HARUHI_ANCHOR_DUMP_KEYS=0:6:1356240 \
  node research/dot/verify-residual15-one-spare.js 8 >audit.log 2>rows8.jsonl
```

For each of the eleven indicated anchored rows, put its single literal record from `rows8.jsonl` into `rows.jsonl` and run:

```sh
HARUHI_PORT_TIERS=2 node research/dot/verify-residual15-tier-ports.js rows.jsonl 220000 >atlas.jsonl
python3 research/dot/verify-residual15-price-complete.py rows.jsonl atlas.jsonl 45
```

All eleven must return `unsat`; a cap or incomplete replay is not a certificate. The existing mask-7 entry point remains supported.
