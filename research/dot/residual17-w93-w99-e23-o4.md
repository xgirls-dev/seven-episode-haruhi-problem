# Exclude even shortfalls two and three with odd shortfall four at W93/W99

At 39 holes and retained value 35, no open nonborrowed retained sequence has two even-hole chains with shortfalls two and three and one odd-hole chain of shortfall four with every other chain saturated. This covers the W93 nine-link, 119-row target and the W99 ten-link, 124-row target only.

The [paired solver](residual17-w93-w99-o2-seven-ones.md) generates 353 templates and retains 259. The numeric resource word is oriented lexicographically under reversal. Each of 1,470 canonical resource words starts with one of 17 first tokens; there are 200 two-token prefixes in the full inventory. The nine first tokens from 64 through 80 are checked directly, and the other eight first tokens are split by all 128 two-token prefixes covering 980 words.

The [ledger](residual17-w93-w99-e23-o4.json) records 7 direct and 32 two-token batches. The verifier checks a disjoint cover of the regenerated inventory and checks the prefix counts against a separate Cartesian-product calculation. Both exact occupancy implementations agree on all counters in every batch and reach no target leaves. Visits across batches can share search prefixes.

This is the forty-second of 55 fixed profiles. The unrestricted interval remains 5,901–5,905 plays.

## Replay

Place the [pinned Halfar capD file](https://github.com/jhalfar/superpermutations/blob/f6716b9c35e868cc971fa0cac030f60aab942837/proofs/n7_5901/table/capD.txt) at capD.txt (Git blob 7a586e78788179679737c6ffa961eb1e7fb00abb). Then generate the pair-prefix variant and regenerate the ledger inventory:

```sh
patch -o /tmp/w99-e23o4-pair-core.cjs research/dot/verify-residual17-w93-w99-o2-seven-ones.js < research/dot/residual17-w93-w99-e23-o4.diff
node research/dot/verify-residual17-w93-w99-e23-o4.js capD.txt /tmp/w99-e23o4-pair-core.cjs inventory
```

Replace inventory with a zero-based batch index, or omit it to replay every batch. Direct batches precede two-token batches.
