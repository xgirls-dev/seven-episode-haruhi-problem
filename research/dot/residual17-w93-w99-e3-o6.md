# Exclude even shortfall three with an odd shortfall six at W93/W99

At 39 holes and retained value 35, no open nonborrowed retained sequence has one even-hole chain of shortfall three and one odd-hole chain of shortfall six with every other chain saturated. This covers the W93 nine-link, 119-row target and the W99 ten-link, 124-row target only.

The [paired solver](residual17-w93-w99-o2-seven-ones.md) generates 2,936 templates and retains 2,069. 8 disjoint batches exhaust all nine canonical first-resource tokens. Both exact occupancy modes agree on all counters and reach no leaves. Visits between batches may share search prefixes.

| First-resource tokens | Visits per mode |
| --- | ---: |
| 0 | 49,299 |
| 2 | 71,963 |
| 4 | 63,982 |
| 6 | 87,529 |
| 8 | 48,413 |
| 10 | 47,024 |
| 12 | 18,756 |
| 14, 16 | 15,688 |

This is the thirty-second of 55 fixed profiles. The unrestricted interval remains 5,901–5,905 plays.

## Replay

Use [pinned Halfar capD](https://github.com/jhalfar/superpermutations/blob/f6716b9c35e868cc971fa0cac030f60aab942837/proofs/n7_5901/table/capD.txt), Git blob `7a586e78788179679737c6ffa961eb1e7fb00abb`. For each row invoke the verifier with that row's token arguments. Compare both modes with the corresponding row in the [ledger](residual17-w93-w99-e3-o6.json).

```sh
node research/dot/verify-residual17-w93-w99-e3-o6.js capD.txt 14 16
```
