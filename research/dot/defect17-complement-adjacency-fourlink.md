# Adjacency packing exclusions with a four-link piece

This certificate extends [circular adjacency packing](defect17-complement-adjacency.md) to 160 capped, nonborrowed signatures that each contain at least one ordinary piece with four weight-four joins. The catalogue uses the verified [shortfall-budget-four overlay](defect17-shortfall-budget34.md) for its row caps. For the four-link pieces in this scope, the hole count is at most 18.

The verifier regenerates capped circular-class footprints and checks each declared partition into two sides. It uses the outgoing adjacency projection, followed by actual relative relabelling and a disjoint class check if the projection admits any match. Across 22,547,873 primary placement attempts, the projection admits a match for just one signature. Its 10,080 exact relative-frame checks all fail. The bit and literal ownership modes agree on every count. No assumption about tiling the unoccupied classes is needed.

The screen now recognizes the larger typed cap identities in the nonborrowed support constraints. Their identifiers are disjoint from the codes for the older packed pair and triple rules, so nothing is added to those rules. The mixed screen falls from 993,845 to 993,471 profiles, a reduction of 374, all at retained weight at least 91. The overall length range remains 5,901–5,905.

```sh
c++ -O3 -std=c++20 research/dot/verify-defect17-complement-adjacency-fourlink.cpp -o /tmp/haruhi-adj-four
node research/dot/verify-defect17-complement-adjacency-fourlink.js capD.txt capD_r.txt /tmp/haruhi-adj-four /tmp/haruhi-adj-four-input
```

Append `geometry-only` to skip the mixed census.
