# The last two loose mask-2 triples above 109

Scope: cost-137 W88/V38, two-marker single-hanger giant ring. The two remaining mask-2 triples at original group bound 110 are excluded. Together with the three prior bound-111 exclusions, this exhausts both loose layers. There are now 921 surviving two-marker triples. No unrestricted playlist-length bound changes.

| Borrow | Final surviving anchor | Crossing required in cell 01235 | Checked support cuts |
|---|---|---|---:|
| 5601234 | 2356014, 3560124, 5601234 | 1023564:2356014 | 3,141 |
| 6501234 | 2365014, 3650124, 6501234 | 1023654:2365014 | 2,775 |

Deleting the respective physical seam prevents any local path decomposition of the 21 classes of cell 01235, even without a row cap. Neither test relies on the seam [certified for the shorter anchor](residual15-forced-seam.md), which is not necessary for the longer anchor. For each remaining anchor, assert its own forced seam and replay the full-model local-support cuts and 60 previously obtained row-cap cuts. Both the default and finite-domain Z3 engines reject both formulas.

The longer anchor initially admitted a relaxed port selection with cell 02351 beyond its recorded tiers. Its specified joins are infeasible in its seven-row allocation. The certificate uses a complete targeted atlas through that count (20,528 signatures at seven rows), rather than treating the earlier incomplete tier as empty.

The keyed anchor audit gives exactly one anchor for 5601234 and two for 6501234. The shorter 6501234 anchor was already excluded. The original-burden-110 layer comprises these two triples, both on mask 2; original burden 111 comprises mask 2 borrow 4560123 and mask 4 borrows 5624013 and 6524013. [Earlier masks 2](residual15-port-cuts.md) and [4](residual15-port-stars.md), [including its tight anchor](residual15-fixed-ports.md), are separately replayable.

## Replay

```sh
HARUHI_ANCHOR_SCREEN=1 HARUHI_ANCHOR_DUMP=1 \
HARUHI_ANCHOR_DUMP_KEYS=4:6:5601234,4:6:6501234 \
  node research/dot/verify-residual15-one-spare.js 2 >audit.log 2>rows2.jsonl
HARUHI_ANCHOR_SCREEN=1 HARUHI_ANCHOR_KEYS=1 \
  node research/dot/verify-residual15-one-spare.js 2 >key-audit.log 2>keys2.jsonl
```

Choose the exact full anchor from the table and save its one line as `rows.jsonl`. Generate a baseline atlas using `HARUHI_PORT_TIERS=2 node research/dot/verify-residual15-tier-ports.js rows.jsonl 220000`. As in the [previous replay](residual15-forced-seam.md#replay), replace the cell-01235 record with the result of `HARUHI_PORT_TIERS=4 HARUHI_PORT_CELL=01235` at cap 1800000. For 6501234, also replace the cell-02351 record with `HARUHI_PORT_TIERS=2 HARUHI_PORT_CELL=02351` at cap 7500000. In each replacement, check that the keys, the minimum, and all already complete tiers match the baseline. Pass the resulting atlas, the anchored row line and the matching `residual15-forced-5601234.txt` or `residual15-forced-6501234-long.txt` to `verify-residual15-seam-certificate.py`, with timeout 85. Run again with `HARUHI_REFINE_DEFAULT=1`. The checker first independently replays the arc deletion, then checks every cut before solving.
