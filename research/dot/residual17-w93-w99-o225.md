# Exclude two odd shortfall twos and one odd shortfall five at W93 and W99

At 39 holes and retained value 35, an open nonborrowed retained sequence cannot have two odd-hole chains of shortfall two and one odd-hole chain of shortfall five, with all other chains saturated. This covers only the W93 nine-link, 119-row target and the W99 ten-link, 124-row target.

The [paired verifier](residual17-w93-w99-o2-seven-ones.md) generates 958 local templates and retains 648. Both canonical first-resource tokens, 3 and 5, are included in the unsharded run. The inherited segment-trim test marks four templates as ineligible for each target. Each occupancy mode visits 147,669 union prefixes, with 51,564 and 147,669 flagged for W93 and W99. The bitset and literal counters agree exactly, and neither reaches a target leaf. This is the eighth completed profile out of 55 at these fixed targets. The unrestricted range remains 5,901–5,905.

With the same pinned capD input, run:

```sh
node research/dot/verify-residual17-w93-w99-o225.js capD.txt
```

Both mode results should match `result` in the [ledger](residual17-w93-w99-o225.json).
