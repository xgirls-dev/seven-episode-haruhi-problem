# Exclude even shortfall four with an odd shortfall five at W93/W99

At 39 holes and retained value 35, no open nonborrowed retained sequence has one even-hole chain of shortfall four and one odd-hole chain of shortfall five with every other chain saturated. This covers the W93 nine-link, 119-row target and the W99 ten-link, 124-row target only.

The [paired solver](residual17-w93-w99-o2-seven-ones.md) generates 1,172 templates and retains 859. Nine disjoint batches exhaust all nine canonical first-resource tokens. Both exact occupancy modes agree on all counters and reach no leaves. Visits between batches may share search prefixes.

| First-resource tokens | Visits per mode |
| --- | ---: |
| 0 | 31,110 |
| 2 | 53,405 |
| 4 | 70,989 |
| 6 | 102,588 |
| 8 | 79,626 |
| 10 | 70,433 |
| 12 | 34,794 |
| 14 | 17,184 |
| 16 | 15,168 |

This is the thirty-fifth of 55 fixed profiles. The unrestricted interval remains 5,901–5,905 plays.

## Replay

Use [pinned Halfar capD](https://github.com/jhalfar/superpermutations/blob/f6716b9c35e868cc971fa0cac030f60aab942837/proofs/n7_5901/table/capD.txt), Git blob `7a586e78788179679737c6ffa961eb1e7fb00abb`. The verifier can regenerate the complete shard inventory and replay one or all of the [ledger](residual17-w93-w99-e4-o5.json) batches. The batch index is zero-based.

```sh
node research/dot/verify-residual17-w93-w99-e4-o5.js capD.txt --ledger inventory
node research/dot/verify-residual17-w93-w99-e4-o5.js capD.txt --ledger all
```
