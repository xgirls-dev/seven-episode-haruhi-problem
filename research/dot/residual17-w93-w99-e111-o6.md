# Exclude three even shortfalls one with an odd shortfall six at W93/W99

At 39 holes and retained value 35, no open nonborrowed retained sequence has three even-hole chains of shortfall one and one odd-hole chain of shortfall six with every other chain saturated. This covers the W93 nine-link, 119-row target and the W99 ten-link, 124-row target only.

The [paired solver](residual17-w93-w99-o2-seven-ones.md) generates 2,870 templates and retains 2,003. As in the [earlier two-mark replay](residual17-w93-w99-e1122-o3.md), the numeric resource word is oriented to its lexicographically smaller direction under reversal. First token 10 is checked directly. The other five first tokens (0, 2, 4, 6, 8) are split by all 85 possible two-token prefixes covering 3,975 canonical resource words. Selected pair prefixes are refined by a third token; the checker verifies coverage of every refined parent. The full inventory has 4,360 canonical resource words and 91 two-token prefixes.

The [ledger](residual17-w93-w99-e111-o6.json) records 1 direct, 54 two-token, and 56 three-token batches. The verifier regenerates the inventory and checks that the batches form a disjoint cover. In each batch, both exact occupancy implementations agree on all counters and reach no target leaves. Visits across batches may share search prefixes.

This is the thirty-fourth of 55 fixed profiles. The unrestricted interval remains 5,901–5,905 plays.

## Replay

From the repository root, place [pinned Halfar capD](https://github.com/jhalfar/superpermutations/blob/f6716b9c35e868cc971fa0cac030f60aab942837/proofs/n7_5901/table/capD.txt) at `capD.txt` (Git blob `7a586e78788179679737c6ffa961eb1e7fb00abb`). Generate the two prefix variants with the included patches and run the verifier.

```sh
patch -o /tmp/w99-e111o6-pair-core.cjs research/dot/verify-residual17-w93-w99-o2-seven-ones.js < research/dot/residual17-w93-w99-e111-o6.diff
patch -o /tmp/w99-e111o6-triple-core.cjs research/dot/verify-residual17-w93-w99-o2-seven-ones.js < research/dot/residual17-w93-w99-e111-o6-triple.diff
node research/dot/verify-residual17-w93-w99-e111-o6.js capD.txt /tmp/w99-e111o6-pair-core.cjs /tmp/w99-e111o6-triple-core.cjs inventory
```

Replace `inventory` with a zero-based batch index to replay that batch, or omit it to replay all batches. Direct batches precede two-token batches, followed by three-token batches.
