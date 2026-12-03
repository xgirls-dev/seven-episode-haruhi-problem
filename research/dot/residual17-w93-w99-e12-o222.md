# Exclude even shortfalls 1 and 2 with three odd shortfall twos at W93/W99

At 39 holes and retained value 35, an open nonborrowed retained sequence cannot have one even-hole chain of shortfall one, one even-hole chain of shortfall two, and three odd-hole chains of shortfall two, with every other chain saturated. This covers only the W93 nine-link, 119-row and W99 ten-link, 124-row targets.

The [paired solver](residual17-w93-w99-o2-seven-ones.md) generates 65 templates and retains 59. The unsharded run covers all 16 canonical first-resource tokens. Both occupancy modes agree on all counters: 560,987 union visits per mode, 179,348 and 556,274 flagged for W93 and W99, respectively, and no leaves at the target depths. This is the thirteenth of 55 fixed profiles, and the ninth of ten with three odd-hole chains. The unrestricted interval remains 5,901–5,905 plays.

With the same pinned capD input, run `node research/dot/verify-residual17-w93-w99-e12-o222.js capD.txt`. Both mode outputs should match `result` in the [ledger](residual17-w93-w99-e12-o222.json).
