# Exclude three odd shortfall threes at W93 and W99

At holes 39 and retained value 35, an open nonborrowed sequence cannot have exactly three odd-hole chains of shortfall three with all other chains saturated. This covers the W93 nine-link, 119-row target and the W99 ten-link, 124-row target only.

The [paired solver](residual17-w93-w99-o2-seven-ones.md) generates 55 candidate local templates and retains 25. Its canonical reversal orientations permit first-resource tokens 3, 5, 7, 9 and 11. Both occupancy modes independently agree, reaching no target leaves after 140,205 union visits in the unsharded run (65,973 flagged W93, 137,669 flagged W99). Separate runs over groups [3,5] and [7,9,11] both exhausted. Their node counts are not additive as unique visits because they share prefixes.

This is the sixth completed profile out of 55 at fixed W93/W99. It does not increase the unrestricted lower bound, and the interval remains 5,901–5,905 plays.

## Reproduce

With the same pinned capD input as the [paired solver](residual17-w93-w99-o2-seven-ones.md), run:

```sh
node research/dot/verify-residual17-w93-w99-o333.js capD.txt
```

The reported results from both modes should match `result` in the [ledger](residual17-w93-w99-o333.json). Append either `3 5` or `7 9 11` to reproduce the separate groups.
