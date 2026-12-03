# Exclude even shortfalls 1, 2, and 4 with an odd shortfall two at W93/W99

At 39 holes and retained value 35, no open nonborrowed retained sequence has one even-hole chain of shortfall one, one even-hole chain of shortfall two, one even-hole chain of shortfall four, and one odd-hole chain of shortfall two with every other chain saturated. This covers the W93 nine-link, 119-row target and the W99 ten-link, 124-row target only.

The [paired solver](residual17-w93-w99-o2-seven-ones.md) generates 288 templates and retains 273. 14 disjoint batches exhaust all twenty-three canonical first-resource tokens. Both exact occupancy modes agree on all counters and reach no leaves. Visits between batches may share search prefixes.

| First-resource tokens | Visits per mode |
| --- | ---: |
| 0 | 525,454 |
| 2 | 808,036 |
| 4 | 913,359 |
| 6, 8, 10 | 604,065 |
| 64 | 482,008 |
| 66 | 503,940 |
| 68 | 588,846 |
| 70, 72 | 497,736 |
| 74, 76, 78 | 66,617 |
| 128 | 95,053 |
| 130 | 226,266 |
| 132 | 353,178 |
| 134, 136 | 927,531 |
| 138, 140, 142, 144 | 457,914 |

This is the twenty-third of 55 fixed profiles. The unrestricted interval remains 5,901–5,905 plays.

## Replay

Use [pinned Halfar capD](https://github.com/jhalfar/superpermutations/blob/f6716b9c35e868cc971fa0cac030f60aab942837/proofs/n7_5901/table/capD.txt), Git blob `7a586e78788179679737c6ffa961eb1e7fb00abb`. For each row invoke the verifier with that row's token arguments. Compare both modes with the corresponding row in the [ledger](residual17-w93-w99-e124-o2.json).

```sh
node research/dot/verify-residual17-w93-w99-e124-o2.js capD.txt 138 140 142 144
```
