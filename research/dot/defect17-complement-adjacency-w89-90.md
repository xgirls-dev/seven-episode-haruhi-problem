# Closing the cap-tight adjacency slice down to retained weight 89

These 48 nonborrowed three-piece signatures have retained weight 89 or 90, so their capped footprints would occupy 655 or 660 circular classes. The proof uses the same outgoing adjacency projection and exact relative-frame fallback as the [91–95 proof](defect17-complement-adjacency-lower.md). It makes no assumption about how the rest of the classes would be covered.

Eight signatures fail the projection immediately. The other 40 have their admissible placements checked against the actual class sets; they also have no disjoint packing. The bit and literal passes agree on all 39,561,796 primary placement attempts and 32,119,920 exact frame alignments per mode.

A coverage replay regenerates all 73 signatures in the same cap-tight typed slice as the [previous 91–102 coverage audit](defect17-complement-adjacency-coverage.md). The restrictions are unchanged except for the two new weights: the ordinary pieces must be nonborrowed, each with at most three weight-four joins and at most 36, 28, 21, or 20 holes respectively. Their caps must sum to the required retained value 35, and the profile must survive the earlier mixed pair and triple screen. Twenty-five signatures contain an already excluded subset. The remaining 48 are exactly the ones checked here. Together the two audits cover this restricted slice at every retained weight from 89 to 102.

The mixed screen falls from 993,950 to 993,845 profiles. All 105 removals are below weight 91. This does not exclude a playlist length or move the 5,901–5,905 range.

```sh
c++ -O3 -std=c++20 research/dot/verify-defect17-complement-adjacency-w89-90.cpp -o /tmp/haruhi-adj-8990
node research/dot/verify-defect17-complement-adjacency-w89-90.js capD.txt capD_r.txt /tmp/haruhi-adj-8990 /tmp/haruhi-adj-8990-input
```

Append `geometry-only` to skip the census and coverage audit.
