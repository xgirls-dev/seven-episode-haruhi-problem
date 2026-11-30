# Closing mask 7, borrow 1345620, by completing three local tiers

Scope: cost-137 W88/V38, the single-hanger two-marker giant ring. Mask 7 with markers (0,6) and borrow `1345620` is excluded. This removes one whole triple at original bound 109, leaving 920 two-marker triples. The unrestricted playlist-length bound is unchanged.

The keyed anchor enumeration gives 15 candidate borrowed rows; five fail the anchored graph screen, leaving ten. The [43-anchor audit](residual15-port-batch.md) had already excluded the length-six anchor starting at `1345620`. The [exact priced-branch proof](residual15-price-branch.md) excludes the length-three anchor starting at `1345620` and the length-four anchor starting at `2134560`.

In each of the other seven anchors, a provisional 120-row relaxed assignment used incomplete tiers at the same cells: `12354`, `13452`, and `15342`. Direct local tests found their chosen joins infeasible at the allocated row counts. The proof does **not** rely on those seven assignments: instead, enumerate all patterns at the next complete tier in those cells, proving completeness up to the exact search cap. The new tier sizes at `12354` and `15342` are 9,733 and 13,866; the third size depends on the anchor.

The prices computed on the original atlas still certify a lower bound after extending it. Each new local option formerly fell under the independent escape relaxation. A new signature absent from both original interface tables gets the original wildcard price at both ends, so prices still cancel. Trim against this original bound, then run the exact branch checker on the expanded but trimmed domains.

| First block of anchor | Length | Nodes | Closed leaves |
|---|---:|---:|---:|
| 1345620 | 2 | 9 | 5 |
| 1345620 | 4 | 7 | 4 |
| 1345620 | 5 | 7 | 4 |
| 2134560 | 2 | 15 | 8 |
| 2134560 | 3 | 7 | 4 |
| 2134560 | 5 | 9 | 5 |
| 2134560 | 6 | 9 | 5 |

## Replay

```sh
HARUHI_ANCHOR_SCREEN=1 HARUHI_ANCHOR_DUMP=1 HARUHI_ANCHOR_DUMP_KEYS=0:6:1345620 \
  node research/dot/verify-residual15-one-spare.js 7 >audit.log 2>rows7.jsonl
HARUHI_ANCHOR_SCREEN=1 HARUHI_ANCHOR_KEYS=1 \
  node research/dot/verify-residual15-one-spare.js 7 >key-audit.log 2>keys7.jsonl
```

Select each literal anchored row by its first block and length from the table. Save its one line as `rows.jsonl` and run:

```sh
HARUHI_PORT_TIERS=2 node research/dot/verify-residual15-tier-ports.js rows.jsonl 220000 >atlas.jsonl
python3 research/dot/verify-residual15-price-complete.py rows.jsonl atlas.jsonl 45
```

The checker regenerates the three additional tiers itself. It starts the branch checks from zero prices and checks the leaf exhaustion for each input. A timeout or a surviving relaxation is not a proof.
