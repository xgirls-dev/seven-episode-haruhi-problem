# Exclude one even shortfall three and three odd shortfall twos at W93 and W99

At 39 holes and retained value 35, an open nonborrowed retained sequence cannot have one even-hole chain of shortfall three and three odd-hole chains of shortfall two, with all other chains saturated. This covers the W93 nine-link, 119-row and W99 ten-link, 124-row targets only.

The [paired verifier](residual17-w93-w99-o2-seven-ones.md) generates 93 local templates and retains 87. The eleven canonical first-resource tokens are 0, 2, 4, 6, 8, 10, 12, 14, 16, 67, and 69. The unsharded replay covers them all and visits 113,429 union prefixes per mode, with 35,202 and 113,429 flagged for W93 and W99. Bitset and literal occupancy counters agree exactly. Neither reaches a target leaf. This is the seventh fixed profile of 55; the unrestricted range remains 5,901–5,905.

With the same pinned capD input, run:

```sh
node research/dot/verify-residual17-w93-w99-e3-o222.js capD.txt
```

Both mode results should match `result` in the [ledger](residual17-w93-w99-e3-o222.json).
