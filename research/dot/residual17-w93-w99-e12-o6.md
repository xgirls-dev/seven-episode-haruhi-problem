# Exclude even shortfalls one and two with an odd shortfall six at W93/W99

At 39 holes and retained value 35, no open nonborrowed retained sequence has two even-hole chains with shortfalls one and two and one odd-hole chain of shortfall six with every other chain saturated. This covers the W93 nine-link, 119-row target and the W99 ten-link, 124-row target only.

The [paired solver](residual17-w93-w99-o2-seven-ones.md) generates 2,908 templates and retains 2,041. As in the [earlier two-mark replay](residual17-w93-w99-e1122-o3.md), the numeric resource word is oriented to its lexicographically smaller direction under reversal. First tokens 74, 76, and 78 are checked directly. The other eleven first tokens (0, 2, 4, 6, 8, 10, 64, 66, 68, 70, 72) are split by all 144 possible two-token prefixes covering 1,336 canonical resource words. The three pair prefixes 4,64 / 4,66 / 4,68 are refined by their third token into 32 individual resource words. The full inventory has 1,524 canonical resource words and 162 two-token prefixes.

The [ledger](residual17-w93-w99-e12-o6.json) records 1 direct, 66 two-token, and 18 three-token batches. The verifier regenerates the inventory and checks that the batches form a disjoint cover. In each batch, both exact occupancy implementations agree on all counters and reach no target leaves. Visits across batches may share search prefixes.

This is the thirty-third of 55 fixed profiles. The unrestricted interval remains 5,901–5,905 plays.

## Replay

From the repository root, place [pinned Halfar capD](https://github.com/jhalfar/superpermutations/blob/f6716b9c35e868cc971fa0cac030f60aab942837/proofs/n7_5901/table/capD.txt) at `capD.txt` (Git blob `7a586e78788179679737c6ffa961eb1e7fb00abb`). Generate the two prefix variants with the included patches and run the verifier.

```sh
patch -o /tmp/w99-e12o6-pair-core.cjs research/dot/verify-residual17-w93-w99-o2-seven-ones.js < research/dot/residual17-w93-w99-e12-o6.diff
patch -o /tmp/w99-e12o6-triple-core.cjs research/dot/verify-residual17-w93-w99-o2-seven-ones.js < research/dot/residual17-w93-w99-e12-o6-triple.diff
node research/dot/verify-residual17-w93-w99-e12-o6.js capD.txt /tmp/w99-e12o6-pair-core.cjs /tmp/w99-e12o6-triple-core.cjs inventory
```

Replace `inventory` with a zero-based batch index to replay that batch, or omit it to replay all batches. Direct batches precede two-token batches, followed by three-token batches.
