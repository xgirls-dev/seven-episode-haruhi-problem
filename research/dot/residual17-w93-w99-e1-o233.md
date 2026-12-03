# Exclude one even one and three odd chains of shortfalls 2, 3, 3 at W93/W99

At 39 holes and retained value 35, an open nonborrowed retained sequence cannot have one even-hole chain of shortfall one, one odd-hole chain of shortfall two, and two odd-hole chains of shortfall three, with all other chains saturated. This covers the W93 nine-link, 119-row target and the W99 ten-link, 124-row target only.

The [paired solver](residual17-w93-w99-o2-seven-ones.md) generates 79 local templates and retains 43. All 13 canonical first-resource tokens are included in the unsharded run. Both occupancy modes agree on all counters: 750,196 union visits per mode, 305,999 and 745,137 flagged at W93 and W99, respectively, and no target leaves. This is the tenth of 55 fixed profiles, and the sixth of ten with three odd-hole chains. The unrestricted interval remains 5,901–5,905 plays.

With the same pinned capD input run:

```sh
node research/dot/verify-residual17-w93-w99-e1-o233.js capD.txt
```

Both outputs should match `result` in the [ledger](residual17-w93-w99-e1-o233.json).
