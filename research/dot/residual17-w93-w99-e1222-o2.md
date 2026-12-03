# Exclude even shortfalls 1, 2, 2, 2 and one odd shortfall two at W93/W99

At 39 holes and retained value 35, an open nonborrowed retained sequence cannot have one even-hole chain of shortfall one, three even-hole chains of shortfall two, and one odd-hole chain of shortfall two, with every other chain saturated. This covers only the W93 nine-link, 119-row and W99 ten-link, 124-row targets.

The [paired solver](residual17-w93-w99-o2-seven-ones.md) generated 65 local templates and retained 59. The full unsharded search hit its budget and is not evidence for exclusion. The ten disjoint batches below cover every first-resource token in the generated inventory. Both occupancy modes agree on every counter within each batch; all batches exhausted without a target leaf. Visits are per batch and may share prefixes across batches.

| First-resource tokens | Visits per mode |
| --- | ---: |
| 0 | 560,813 |
| 2 | 775,324 |
| 4 | 854,762 |
| 6 | 305,844 |
| 8, 10 | 228,934 |
| 64 | 1,482,191 |
| 66 | 1,254,323 |
| 68 | 1,502,948 |
| 70, 72 | 1,125,546 |
| 74, 76, 78 | 144,210 |

This is the fifteenth of 55 fixed profiles. The unrestricted minimum still lies between 5,901 and 5,905 plays.

## Replay

Use the [exact pinned Halfar capD input](https://github.com/jhalfar/superpermutations/blob/f6716b9c35e868cc971fa0cac030f60aab942837/proofs/n7_5901/table/capD.txt) (Git blob `7a586e78788179679737c6ffa961eb1e7fb00abb`). Run one invocation for each row of the table, replacing the arguments after `capD.txt` by that row's tokens separated by spaces. Both modes should match that row's result in the [ledger](residual17-w93-w99-e1222-o2.json).

```sh
node research/dot/verify-residual17-w93-w99-e1222-o2.js capD.txt 74 76 78
```
