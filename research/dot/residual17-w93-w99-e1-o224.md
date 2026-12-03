# Exclude one even one and three odd chains of shortfalls 2, 2, 4 at W93/W99

At 39 holes and retained value 35, an open nonborrowed retained sequence cannot have one even-hole chain of shortfall one, two odd-hole chains of shortfall two, and one odd-hole chain of shortfall four, with all other chains saturated. This covers only the W93 nine-link, 119-row target and the W99 ten-link, 124-row target.

The [paired solver](residual17-w93-w99-o2-seven-ones.md) generates 258 local templates and retains 158. All eight canonical first-resource tokens are included in the unsharded run. Both occupancy modes agree on all counters: 445,200 union visits per mode, 157,056 and 445,200 flagged at W93 and W99, respectively, and no target leaves. This is the eleventh of 55 fixed profiles and the seventh of ten with three odd-hole chains. The unrestricted interval remains 5,901–5,905 plays.

With the same pinned capD input run:

```sh
node research/dot/verify-residual17-w93-w99-e1-o224.js capD.txt
```

Both mode results should match `result` in the [ledger](residual17-w93-w99-e1-o224.json).
