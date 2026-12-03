# Exclude the three odd shortfalls 2, 3, and 4 at W93 and W99

At 39 holes and retained value 35, an open nonborrowed retained sequence cannot have three odd-hole chains of shortfalls two, three, and four respectively, with all other chains saturated. This covers only the W93 nine-link, 119-row target and W99 ten-link, 124-row target.

The [paired verifier](residual17-w93-w99-o2-seven-ones.md) generates 295 local templates and retains 165. The unsharded run covers all seven canonical first-resource tokens: 3, 5, 67, 69, 71, 73, 75. Each occupancy mode visits 247,778 union prefixes. Of those, 106,759 and 246,249 are flagged for W93 and W99 respectively. Both modes agree on all counters, and neither reaches a target leaf. This is the ninth excluded profile out of 55 at these fixed targets; the unrestricted interval remains 5,901–5,905 plays.

With the same pinned capD input, run:

```sh
node research/dot/verify-residual17-w93-w99-o234.js capD.txt
```

Both mode results should match `result` in the [ledger](residual17-w93-w99-o234.json).
