# C079: Four first-interior heavy-24 exclusions

Scope: cost-137 W102/V35, H48/R128, one open nonborrowed chain, nine links and marked shortfalls 3+15. The heavy chain occupies zero-based position 1 and has 24 holes. Reversal addresses the corresponding mirror position.

| Light, heavy holes | Arithmetic profiles | Right exteriors | Relative joins | Disjoint joins | Reach-closed orbits |
|---|---:|---:|---:|---:|---:|
| (6,24) | 6,946 | 8 | 40,320 | 8 | 2 |
| (8,24) | 9,554 | 128 | 2,741,760 | 128 | 8 |
| (10,24) | 9,044 | 144 | 4,919,040 | 0 | 0 |
| (16,24) | 1,911 | 800 | 12,096,000 | 0 | 0 |

For (10,24) and (16,24), every relative exterior join repeats a rotation class across the two sides. For (6,24) and (8,24), the remaining 136 placements fall into ten orbits. In every orbit, some required rotation class cannot be reached on a path that connects both boundary seams. Two independently implemented reachability traversals agree on every orbit and multiplicity.

The pairs (12,24) and (14,24) are not covered by this certificate. The unrestricted lower bound is unchanged.

In a full checkout, run `sha256sum -c SHA256SUMS && python3 verify.py` here with Python 3 and Node.js. This replays both the uncapped exterior census and the relevant reachability checks without an optimizer.
