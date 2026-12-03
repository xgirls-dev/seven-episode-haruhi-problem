# Exclude even shortfalls 1, 3, and 3 with an odd shortfall two at W93/W99

At 39 holes and retained value 35, no open nonborrowed retained sequence has one even-hole chain of shortfall one, two even-hole chains of shortfall three, and one odd-hole chain of shortfall two with every other chain saturated. This covers the W93 nine-link, 119-row target and the W99 ten-link, 124-row target only.

The [paired solver](residual17-w93-w99-o2-seven-ones.md) generates 108 templates and retains 102. Eight disjoint batches exhaust all fifteen canonical first-resource tokens. Both exact occupancy modes agree on all counters and reach no leaves. Visits between batches may share search prefixes.

| First-resource tokens | Visits per mode |
| --- | ---: |
| 0 | 289,233 |
| 2 | 448,047 |
| 4 | 496,312 |
| 6, 8, 10 | 314,545 |
| 64 | 356,033 |
| 66 | 574,658 |
| 68, 70, 72 | 1,390,365 |
| 74, 76, 78, 80 | 224,324 |

This is the twenty-second of 55 fixed profiles. The unrestricted interval remains 5,901–5,905 plays.

## Replay

Use [pinned Halfar capD](https://github.com/jhalfar/superpermutations/blob/f6716b9c35e868cc971fa0cac030f60aab942837/proofs/n7_5901/table/capD.txt), Git blob `7a586e78788179679737c6ffa961eb1e7fb00abb`. For each row invoke the verifier with that row's token arguments. Compare both modes with the corresponding row in the [ledger](residual17-w93-w99-e133-o2.json).

```sh
node research/dot/verify-residual17-w93-w99-e133-o2.js capD.txt 74 76 78 80
```
