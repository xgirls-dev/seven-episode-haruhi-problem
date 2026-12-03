# Exclude one odd shortfall nine at W93/W99

At 39 holes and retained value 35, no open nonborrowed retained sequence has one odd-hole chain of shortfall nine with every other chain saturated. This covers the W93 nine-link, 119-row target and the W99 ten-link, 124-row target only.

The [paired solver](residual17-w93-w99-o2-seven-ones.md) generates 83,585 templates and retains 51,723. 11 disjoint batches exhaust all fourteen canonical first-resource tokens. Both exact occupancy modes agree on all counters and reach no leaves. Visits between batches may share search prefixes.

| First-resource tokens | Visits per mode |
| --- | ---: |
| 3 | 12,311 |
| 5 | 12,259 |
| 7 | 12,331 |
| 9 | 12,421 |
| 11 | 15,296 |
| 13 | 16,563 |
| 15 | 29,166 |
| 17 | 29,059 |
| 19 | 40,847 |
| 21 | 28,666 |
| 23, 25, 27, 29 | 33,807 |

This is the twenty-eighth of 55 fixed profiles. The unrestricted interval remains 5,901–5,905 plays.

## Replay

Use [pinned Halfar capD](https://github.com/jhalfar/superpermutations/blob/f6716b9c35e868cc971fa0cac030f60aab942837/proofs/n7_5901/table/capD.txt), Git blob `7a586e78788179679737c6ffa961eb1e7fb00abb`. For each row invoke the verifier with that row's token arguments. Compare both modes with the corresponding row in the [ledger](residual17-w93-w99-o9.json).

```sh
node research/dot/verify-residual17-w93-w99-o9.js capD.txt 23 25 27 29
```
