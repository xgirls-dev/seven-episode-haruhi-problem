# Exclude even shortfalls 1 and 6 with one odd shortfall 2 at W93/W99

At 39 holes and retained value 35, an open nonborrowed retained sequence cannot have one even-hole chain of shortfall one, one even-hole chain of shortfall six, and one odd-hole chain of shortfall two, with all other chains saturated. This covers only the W93 nine-link, 119-row and W99 ten-link, 124-row targets.

The [paired solver](residual17-w93-w99-o2-seven-ones.md) generates 2,675 local templates and retains 1,911. The segment-trim test excludes 88 for each target. The initial unsharded attempt timed out during the second occupancy mode and is not counted. The nine disjoint batches below cover all seventeen first-resource tokens. Both exact modes agree on every counter within each complete batch and reach no target leaves. Visits may share prefixes between batches.

| First-resource tokens | Visits per mode |
| --- | ---: |
| 0 | 115,486 |
| 2 | 214,208 |
| 4 | 294,218 |
| 6, 8, 10 | 201,806 |
| 66, 68 | 43,519 |
| 70 | 82,182 |
| 72 | 231,647 |
| 74, 76, 78, 80 | 558,246 |
| 82, 84, 86 | 23,720 |

This is the twentieth of 55 fixed profiles. The unrestricted interval remains 5,901–5,905 plays.

## Replay

Use [pinned Halfar capD](https://github.com/jhalfar/superpermutations/blob/f6716b9c35e868cc971fa0cac030f60aab942837/proofs/n7_5901/table/capD.txt), Git blob `7a586e78788179679737c6ffa961eb1e7fb00abb`. Run each row in a separate invocation, replacing the token arguments after `capD.txt`. Compare both modes with the corresponding row in the [ledger](residual17-w93-w99-e16-o2.json).

```sh
node research/dot/verify-residual17-w93-w99-e16-o2.js capD.txt 82 84 86
```
