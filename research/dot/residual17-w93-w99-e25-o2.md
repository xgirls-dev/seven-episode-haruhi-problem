# Exclude even shortfalls 2 and 5 with one odd shortfall 2 at W93/W99

At 39 holes and retained value 35, an open nonborrowed retained sequence cannot have one even-hole chain of shortfall two, one even-hole chain of shortfall five, and one odd-hole chain of shortfall two, with every other chain saturated. The scope is the W93 nine-link, 119-row target and the W99 ten-link, 124-row target.

The [paired solver](residual17-w93-w99-o2-seven-ones.md) generates 759 templates and retains 650. The unsharded search covers all 18 canonical first-resource tokens. The two exact occupancy modes agree on all counters: 1,641,508 union visits per mode, 692,457 and 1,609,890 flagged for W93 and W99, respectively, and no leaves. This is the nineteenth excluded profile out of 55 at these fixed targets. The unrestricted interval remains 5,901–5,905 plays.

Use [pinned Halfar capD](https://github.com/jhalfar/superpermutations/blob/f6716b9c35e868cc971fa0cac030f60aab942837/proofs/n7_5901/table/capD.txt), Git blob `7a586e78788179679737c6ffa961eb1e7fb00abb`. Run `node research/dot/verify-residual17-w93-w99-e25-o2.js capD.txt`. Both mode outputs should match `result` in the [ledger](residual17-w93-w99-e25-o2.json).
