# Exclude even shortfalls 2, 2, and 3 with one odd shortfall 2 at W93/W99

At 39 holes and retained value 35, an open nonborrowed retained sequence cannot have two even-hole chains of shortfall two, one even-hole chain of shortfall three, and one odd-hole chain of shortfall two, with all other chains saturated. This covers the W93 nine-link, 119-row and W99 ten-link, 124-row targets only.

The [paired solver](residual17-w93-w99-o2-seven-ones.md) generated 131 local templates and retained 125. The full unsharded run hit a search limit and is not part of the result. Ten disjoint batches cover all seventeen first-resource tokens. Both exact occupancy modes agree on every counter in each complete batch and reach no target leaves. Visits can share prefixes across batches.

| First-resource tokens | Visits per mode |
| --- | ---: |
| 0 | 821,575 |
| 2 | 821,374 |
| 4, 64 | 1,105,358 |
| 6 | 390,887 |
| 8, 10 | 488,535 |
| 12, 14 | 33,502 |
| 66 | 261,505 |
| 68 | 266,277 |
| 70, 72, 74 | 497,396 |
| 76, 78, 80 | 42,697 |

This is the eighteenth excluded profile of 55 at these fixed targets. The unrestricted interval remains 5,901–5,905 plays.

## Replay

Use [pinned Halfar capD](https://github.com/jhalfar/superpermutations/blob/f6716b9c35e868cc971fa0cac030f60aab942837/proofs/n7_5901/table/capD.txt), blob `7a586e78788179679737c6ffa961eb1e7fb00abb`. Run each row as a separate invocation, replacing the token arguments after `capD.txt`. Compare both modes with the corresponding row in the [ledger](residual17-w93-w99-e223-o2.json).

```sh
node research/dot/verify-residual17-w93-w99-e223-o2.js capD.txt 76 78 80
```
