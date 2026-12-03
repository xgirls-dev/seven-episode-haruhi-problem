# Exclude even shortfalls 1, 1, and 5 with an odd shortfall two at W93/W99

At 39 holes and retained value 35, no open nonborrowed retained sequence has two even-hole chains of shortfall one, one even-hole chain of shortfall five, and one odd-hole chain of shortfall two with every other chain saturated. This covers the W93 nine-link, 119-row target and the W99 ten-link, 124-row target only.

The [paired solver](residual17-w93-w99-o2-seven-ones.md) generates 736 templates and retains 627. 9 disjoint batches exhaust all sixteen canonical first-resource tokens. Both exact occupancy modes agree on all counters and reach no leaves. Visits between batches may share search prefixes.

| First-resource tokens | Visits per mode |
| --- | ---: |
| 0 | 474,785 |
| 2 | 664,829 |
| 4 | 783,217 |
| 6, 8, 10 | 462,658 |
| 66 | 46,018 |
| 68 | 138,271 |
| 70 | 239,919 |
| 72, 74, 76 | 766,435 |
| 78, 80, 82, 84 | 59,418 |

This is the twenty-fourth of 55 fixed profiles. The unrestricted interval remains 5,901–5,905 plays.

## Replay

Use [pinned Halfar capD](https://github.com/jhalfar/superpermutations/blob/f6716b9c35e868cc971fa0cac030f60aab942837/proofs/n7_5901/table/capD.txt), Git blob `7a586e78788179679737c6ffa961eb1e7fb00abb`. For each row invoke the verifier with that row's token arguments. Compare both modes with the corresponding row in the [ledger](residual17-w93-w99-e115-o2.json).

```sh
node research/dot/verify-residual17-w93-w99-e115-o2.js capD.txt 78 80 82 84
```
