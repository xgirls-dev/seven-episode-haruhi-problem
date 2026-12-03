# Exclude two even shortfalls of three with odd shortfall three at W93/W99

At 39 holes and retained value 35, no open nonborrowed retained sequence has two even-hole chains with shortfall three and one odd-hole chain with shortfall three, with every other chain saturated. This covers only the W93 nine-link, 119-row target and the W99 ten-link, 124-row target.

The [paired solver](residual17-w93-w99-o2-seven-ones.md) generates 136 templates and retains 106. The verifier independently selects an even-hole resource multiset of size two and one odd-hole resource, orders them, and keeps the smaller direction under reversal. This gives 616 canonical words across nine heads and 124 pair prefixes. Every word is assigned to exactly one job in the [ledger](residual17-w93-w99-e33-o3.json). Both exact occupancy implementations agree on every job and reach no target leaves. Visits can repeat across jobs; the coverage unit is the marked word, not a visited search state.

This is the forty-eighth of 55 fixed profiles. The unrestricted interval remains 5,901–5,905 plays.

## Replay

Place the [pinned Halfar capD file](https://github.com/jhalfar/superpermutations/blob/f6716b9c35e868cc971fa0cac030f60aab942837/proofs/n7_5901/table/capD.txt) at `capD.txt` (Git blob `7a586e78788179679737c6ffa961eb1e7fb00abb`). Construct the prefix variant and regenerate the disjoint coverage:

```sh
patch -o /tmp/w99-e33o3-pair-core.cjs research/dot/verify-residual17-w93-w99-o2-seven-ones.js < research/dot/residual17-w93-w99-e23-o4.diff
node research/dot/verify-residual17-w93-w99-e33-o3.js capD.txt /tmp/w99-e33o3-pair-core.cjs unused inventory
```

Replace `inventory` with a zero-based batch index, or use `all` for all batches. All six batches use first-mark groups.
