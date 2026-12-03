# Exclude even shortfalls 1, 1, 1, and 4 with an odd shortfall two at W93/W99

At 39 holes and retained value 35, no open nonborrowed retained sequence has three even-hole chains of shortfall one, one even-hole chain of shortfall four, and one odd-hole chain of shortfall two with every other chain saturated. This covers the W93 nine-link, 119-row target and the W99 ten-link, 124-row target only.

The [paired solver](residual17-w93-w99-o2-seven-ones.md) generates 250 templates and retains 235. 11 disjoint batches exhaust all fifteen canonical first-resource tokens. Both exact occupancy modes agree on all counters and reach no leaves. Visits between batches may share search prefixes.

| First-resource tokens | Visits per mode |
| --- | ---: |
| 0 | 915,006 |
| 2 | 1,154,544 |
| 4 | 1,254,968 |
| 6 | 417,785 |
| 8, 10 | 288,983 |
| 64 | 87,231 |
| 66 | 192,227 |
| 68 | 263,252 |
| 70 | 323,240 |
| 72, 74 | 368,406 |
| 76, 78, 80 | 60,948 |

This is the twenty-fifth of 55 fixed profiles. The unrestricted interval remains 5,901–5,905 plays.

## Replay

Use [pinned Halfar capD](https://github.com/jhalfar/superpermutations/blob/f6716b9c35e868cc971fa0cac030f60aab942837/proofs/n7_5901/table/capD.txt), Git blob `7a586e78788179679737c6ffa961eb1e7fb00abb`. For each row invoke the verifier with that row's token arguments. Compare both modes with the corresponding row in the [ledger](residual17-w93-w99-e1114-o2.json).

```sh
node research/dot/verify-residual17-w93-w99-e1114-o2.js capD.txt 76 78 80
```
