# Seven single-anchor exclusions in mask 8

Scope: cost-137 W88/V38, the single-hanger two-marker giant-ring branch with mask 8 and markers `(0,6)`. Seven further borrowed entries are excluded. This leaves 911 triples in this restricted branch; it does not change the unrestricted playlist-length bound.

For each entry, the anchored audit leaves exactly one literal borrowed row. The other literal options fail the earlier necessary conditions. The [integer price replay](verify-residual15-price-complete.py) closes that last row after completing the specified local port tiers. A higher tier request enumerates every intervening tier, and the checker compares the completed prefix to the original atlas.

| Borrow | Original bound | Literal anchors before screening | Only surviving row | Complete through extra tiers | Exact nodes |
|---|---:|---:|---|---|---:|
| 1235460 | 107 | 2 | 1235460, 2354610 | 12345 +3, 12354 +3, 13452 +3, 14253 +2, 14532 +3 | 127 |
| 1623450 | 109 | 3 | 1623450, 6234510 | 12354 +2, 13452 +3 | 135 |
| 1635420 | 109 | 3 | 1635420, 6354210 | 13452 +3 | 27 |
| 2135640 | 109 | 3 | 4213560, 2135640 | 12354 +2, 13452 +3 | 123 |
| 4153620 | 109 | 3 | 2415360, 4153620 | 12354 +2, 13452 +3 | 31 |
| 5123640 | 109 | 3 | 4512360, 5123640 | 12354 +2, 13452 +3 | 45 |
| 6152340 | 109 | 2 | 4615230, 6152340 | 12354 +2, 13452 +3 | 27 |

## Replay

Use the [same audit and exact integer checker](residual15-price-mask8-borrow1536420.md) with `HARUHI_ANCHOR_DUMP_KEYS` set to the relevant `0:6:<borrow>` in mask 8. Each key above must emit exactly one literal row record. Each replay must return `unsat` at the stated node count; unfinished tiers and timed-out searches cannot certify an exclusion. The other mask-8 single-anchor cases are not claimed here.
