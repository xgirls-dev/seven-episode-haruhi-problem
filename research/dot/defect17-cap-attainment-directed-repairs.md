# Directed one-row repairs of forbidden cap pairs

This extends the [wide mixed-profile packing screen](defect17-cap-attainment-wide.md), including its four small-weight pairs. It does not close a ten-link single-sequence quota or change the unrestricted 5,901–5,905 interval.

For a forbidden maximum pair at weights a and b, test the case where exactly one constituent loses one row at the same hole count. Take each direction for which the cap-minus-one catalogue is available and the product of literal catalogue sizes is at most 300. The covered repair weights are 0 through 24, 26, 27, and 34. Equal weights need one test up to interchange of the constituents. No other direction is excluded here.

The replay places the type with fewer templates at identity, using the larger weight's entry first in a tie. It searches all relative relabelings of the other template (and stops on the first disjoint relaxed placement). One method directly tests each relabeling for a collision. The other filters surviving relabelings by one class at a time. The methods agree on all **166 substitutions** and **17,392 entered template combinations** per mode. There are 141 negative directions across 114 distinct pair rules; 25 directions permit a relaxed disjoint placement, which does not prove either attachment or a full sequence.

## Directed deficit inequalities

Keep the old packing inequalities. For each pair with a proved negative repair direction, require a weighted deficit of at least two. The coefficient is one for a constituent whose sole one-row loss has been ruled out and two for an allowed or untested direction. If both directions fail, then at least two rows must be lost in the pair. Do not infer anything from a missing direction. Apply these inequalities only at the exact pinned zero-link caps. The exact integer deficit search retains the inherited joint bound and every earlier pair and triple.

| Screen | Four census counts | Retained weight at least 91 |
|---|---|---|
| Wide screen plus small weights | 316038, 498197, 230449, 19503 | 273376, 438858, 210634, 19503 |
| Add directed repairs | 315276, 496232, 228635, 19010 | 272803, 437276, 209018, 19010 |

This excludes **5,034 further relaxed mixed profiles**, including 4,264 at retained weight at least 91.

```sh
node research/dot/verify-defect17-cap-attainment-directed-repairs.js capD.txt capD_r.txt
```

Append `rules-only` to skip the two census passes.
