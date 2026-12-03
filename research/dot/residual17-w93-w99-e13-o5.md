# Exclude even shortfalls one and three with an odd shortfall five at W93/W99

At 39 holes and retained value 35, no open nonborrowed retained sequence has two even-hole chains with shortfalls one and three and one odd-hole chain of shortfall five with every other chain saturated. This covers the W93 nine-link, 119-row target and the W99 ten-link, 124-row target only.

The [paired solver](residual17-w93-w99-o2-seven-ones.md) generates 1,045 templates and retains 741. As in the [earlier two-mark replay](residual17-w93-w99-e1122-o3.md), the numeric resource word is oriented to its lexicographically smaller direction under reversal. First tokens from 64 through 80 are checked directly. The other six first tokens (0, 2, 4, 6, 8, 10) are split by all 108 possible two-token prefixes covering 944 canonical resource words. The full inventory has 1,416 canonical resource words and 162 two-token prefixes.

The [ledger](residual17-w93-w99-e13-o5.json) records 7 direct and 36 two-token batches. The verifier regenerates the inventory and checks that the batches form a disjoint cover. In each batch, both exact occupancy implementations agree on all counters and reach no target leaves. Visits across batches may share search prefixes.

This is the thirty-seventh of 55 fixed profiles. The unrestricted interval remains 5,901–5,905 plays.

## Replay

From the repository root, place [pinned Halfar capD](https://github.com/jhalfar/superpermutations/blob/f6716b9c35e868cc971fa0cac030f60aab942837/proofs/n7_5901/table/capD.txt) at `capD.txt` (Git blob `7a586e78788179679737c6ffa961eb1e7fb00abb`). Generate the pair-prefix variant with the included patch and run the verifier.

```sh
patch -o /tmp/w99-e13o5-pair-core.cjs research/dot/verify-residual17-w93-w99-o2-seven-ones.js < research/dot/residual17-w93-w99-e13-o5.diff
node research/dot/verify-residual17-w93-w99-e13-o5.js capD.txt /tmp/w99-e13o5-pair-core.cjs inventory
```

Replace `inventory` with a zero-based batch index to replay that batch, or omit it to replay all batches. Direct batches precede two-token batches.
