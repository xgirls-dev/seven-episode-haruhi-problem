# Exclude an even shortfall seven and an odd shortfall two at W93/W99

At 39 holes and retained value 35, an open nonborrowed retained sequence cannot have one even-hole chain of shortfall seven and one odd-hole chain of shortfall two, with every other chain saturated. The scope is the W93 nine-link, 119-row target and W99 ten-link, 124-row target only.

The [paired solver](residual17-w93-w99-o2-seven-ones.md) generates 9066 local templates and retains 5789. The four disjoint batches below cover all thirteen canonical first-resource tokens. Both occupancy modes agree on every counter within each complete batch and reach no leaves. Visits between batches may share prefixes.

| First-resource tokens | Visits per mode |
| --- | ---: |
| 2, 4, 6, 8 | 61,065 |
| 10, 12, 14 | 325,194 |
| 16, 18, 20 | 91,242 |
| 22, 24, 26 | 11,296 |

This is the twenty-first excluded profile of 55 at these fixed targets. The unrestricted interval remains 5,901–5,905 plays.

## Replay

Use [pinned Halfar capD](https://github.com/jhalfar/superpermutations/blob/f6716b9c35e868cc971fa0cac030f60aab942837/proofs/n7_5901/table/capD.txt), Git blob `7a586e78788179679737c6ffa961eb1e7fb00abb`. Run each row in a separate invocation, replacing the token arguments after `capD.txt`. Both mode outputs should match the row in the [ledger](residual17-w93-w99-e7-o2.json).

```sh
node research/dot/verify-residual17-w93-w99-e7-o2.js capD.txt 22 24 26
```
