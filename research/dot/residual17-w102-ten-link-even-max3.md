# Twelve even-only ten-link quotas with maximum shortfall three

Scope: retained weight 102, value 35, ten weight-four joins, 42 holes and 127 rows. All eleven chains have even holes. Every chain's shortfall is at most three and at least one has shortfall three. This scope is disjoint from the [previous six quotas with maximum shortfall two](residual17-w102-ten-link-even-small.md).

With a shortfall-three chains and b shortfall-two chains, the shortfall-one count is 12 − 3a − 2b and the rest have shortfall zero. For a = 1, 2, 3, 4, the admissible b ranges are 0–4, 0–3, 0–1 and 0. This gives twelve quotas checked together.

Generate the 137 normalized templates at these shapes and compare the two catalogue constructions by geometry. The traversal tests exact joins and circular-class disjointness in an absolute alphabet frame. It checks all row caps ending at a newly placed chain. Its suffix table tracks the remaining holes, shortfall, and whether a shortfall-three chain is still required. Reversal permits taking the starting shape no larger than the ending shape in (holes, shortfall) order; the suffix table enforces that restriction.

The bit-mask and explicit-mark traversals agree at every depth. Roots 0, 1, 2 and 4 were split across 15, 21, 41 and 12 disjoint first-move ranges, respectively. The replay verifies contiguous coverage against the count of eligible first moves from each root and removes the duplicate visit to the root before totaling the depths. All 137 roots, totaling 896,605,577 visits per mode, are exhausted without a complete sequence.

```sh
node research/dot/verify-residual17-w102-ten-link-even-max3-input.js capD.txt capD_r.txt /tmp/haruhi-max3.txt
c++ -O3 -std=c++20 research/dot/verify-residual17-w102-ten-link-even-max3.cpp -o /tmp/haruhi-max3
node research/dot/verify-residual17-w102-ten-link-even-max3-replay.js /tmp/haruhi-max3.txt /tmp/haruhi-max3
```

You can append a root index, or a split root and its starting first-move index, to audit a smaller portion. The unrestricted 5,901–5,905 range is unchanged.
