# Exclude even shortfall five with an odd shortfall four at W93/W99

At 39 holes and retained value 35, no open nonborrowed retained sequence has one even-hole chain of shortfall five and one odd-hole chain of shortfall four with every other chain saturated. This covers the W93 nine-link, 119-row target and the W99 ten-link, 124-row target only.

The [paired solver](residual17-w93-w99-o2-seven-ones.md) generates 943 templates and retains 746. Ten disjoint batches exhaust all ten canonical first-resource tokens. Both exact occupancy modes agree on all counters and reach no leaves. Visits between batches may share search prefixes.

| First-resource tokens | Visits per mode |
| --- | ---: |
| 2 | 26,951 |
| 4 | 56,476 |
| 6 | 90,851 |
| 8 | 144,152 |
| 10 | 84,347 |
| 12 | 68,361 |
| 14 | 28,283 |
| 16 | 21,267 |
| 18 | 13,230 |
| 20 | 10,636 |

This is the fortieth of 55 fixed profiles. The unrestricted interval remains 5,901–5,905 plays.

## Replay

Use [pinned Halfar capD](https://github.com/jhalfar/superpermutations/blob/f6716b9c35e868cc971fa0cac030f60aab942837/proofs/n7_5901/table/capD.txt), Git blob `7a586e78788179679737c6ffa961eb1e7fb00abb`. The verifier can regenerate the complete shard inventory and replay one or all of the [ledger](residual17-w93-w99-e5-o4.json) batches. The batch index is zero-based.

```sh
node research/dot/verify-residual17-w93-w99-e5-o4.js capD.txt --ledger inventory
node research/dot/verify-residual17-w93-w99-e5-o4.js capD.txt --ledger all
```
