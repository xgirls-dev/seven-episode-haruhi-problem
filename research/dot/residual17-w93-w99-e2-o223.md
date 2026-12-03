# Exclude one even shortfall two and odd shortfalls 2, 2, 3 at W93/W99

At 39 holes and retained value 35, an open nonborrowed retained sequence cannot have one even-hole chain of shortfall two, two odd-hole chains of shortfall two, and one odd-hole chain of shortfall three, with all other chains saturated. The scope is the W93 nine-link, 119-row target and the W99 ten-link, 124-row target only.

The [paired solver](residual17-w93-w99-o2-seven-ones.md) generates 102 templates and retains 66. The unsharded run covers all ten canonical first-resource tokens. The two occupancy modes agree on all counters: 378,120 union visits per mode, 127,032 and 372,231 flagged for W93 and W99 respectively, and no leaves. This is the twelfth excluded profile of 55 at these fixed targets, and the eighth of ten with three odd-hole chains. The unrestricted interval remains 5,901–5,905 plays.

With the same pinned capD input, run `node research/dot/verify-residual17-w93-w99-e2-o223.js capD.txt`. Both outputs should match `result` in the [ledger](residual17-w93-w99-e2-o223.json).
