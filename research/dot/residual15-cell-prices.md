# Whole-cell interface prices give two tight row bounds

Scope: cost-137 W88/V38, single-hanger, two-marker giant-ring branch. No anchor or triple is excluded here; the overall length bound is unchanged.

Give each literal interface signature an integer price, added at one endpoint cell and subtracted at the other. Use a separate value for each recognized signature and one wildcard for unlisted signatures. A real ring agrees on each interface, so its added and subtracted prices cancel exactly.

At each cell, take the least priced cost of a complete local pattern across all recorded tiers. Also admit an escape at the first incomplete tier. Its interface choices are relaxed independently, so its priced cost is bounded below by its tier plus the cheapest signed price at each incidence. Summing these local minima bounds the extra rows in any ring. The integer checker verifies the full minima and cancels prices by construction; it does not trust the optimization method that proposed the prices.

Given a certified lower bound l and an extra-row budget B, a true ring cannot spend more than B-l above any one cell's priced minimum. This removes whole local signatures without guessing the joins on any neighbor. Incomplete tiers still escape as before. The resulting filtered tables are necessary for the same 120-row budget.

| Mask 7, markers (0,6), borrow 1345620 | Exact integer row lower bound | Recorded patterns before | Patterns kept |
|---|---:|---:|---:|
| anchor starts 1345620, length 3 | 120 | 125,999 | 5,889 |
| anchor starts 2134560, length 4 | 120 | 122,437 | 5,559 |

The two time-bounded whole-cell stitching runs after filtering did not settle either anchor. These are bounds and pruning, not proof of infeasibility. In 31 previously open anchors screened in the pilot, the integer bounds were 118 on nine, 119 on twenty, and 120 on the two above.

## Replay

```sh
HARUHI_ANCHOR_SCREEN=1 HARUHI_ANCHOR_DUMP=1 HARUHI_ANCHOR_DUMP_KEYS=0:6:1345620 \
  node research/dot/verify-residual15-one-spare.js 7 >audit.log 2>rows7.jsonl
```

Select one literal anchor row: either `["1345620","3456210","4562130"]` or `["2134560","1345620","3456210","4562130"]`. Save that one line as `rows.jsonl`. Then run:

```sh
HARUHI_PORT_TIERS=2 node research/dot/verify-residual15-tier-ports.js rows.jsonl 220000 >atlas.jsonl
python3 research/dot/verify-residual15-cell-prices.py \
  rows.jsonl atlas.jsonl research/dot/residual15-price-1345620-3.txt pruned.jsonl
```

Use `residual15-price-2134560-4.txt` for the length-four anchor. The checker requires NumPy and only uses integer arithmetic. The certificate files contain base85-encoded gzip JSON with the keyed input, scaling factor, and price vector.
