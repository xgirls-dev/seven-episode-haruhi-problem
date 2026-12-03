# Exclude even shortfalls 3 and 4 with odd shortfall 2 at W93/W99

At 39 holes and retained value 35, an open nonborrowed retained sequence cannot have one even-hole chain of shortfall three, one even-hole chain of shortfall four, and one odd-hole chain of shortfall two, with every other chain saturated. This covers the W93 nine-link, 119-row target and the W99 ten-link, 124-row target only.

The [paired solver](residual17-w93-w99-o2-seven-ones.md) generates 316 templates and retains 301. The unsharded replay covers all 18 canonical first-resource tokens. Both occupancy modes agree on the complete counters: 1,436,344 union visits per mode, 583,706 and 1,436,344 flagged for W93 and W99, respectively, and no leaves. This is the seventeenth of 55 fixed profiles. The unrestricted interval remains 5,901–5,905 plays.

Use [pinned Halfar capD](https://github.com/jhalfar/superpermutations/blob/f6716b9c35e868cc971fa0cac030f60aab942837/proofs/n7_5901/table/capD.txt), blob `7a586e78788179679737c6ffa961eb1e7fb00abb`. Run `node research/dot/verify-residual17-w93-w99-e34-o2.js capD.txt`; both results should match `result` in the [ledger](residual17-w93-w99-e34-o2.json).
