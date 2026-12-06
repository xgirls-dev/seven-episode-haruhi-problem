# C082: Two first-interior heavy-26 exclusions

Scope: cost-137 W102/V35, H48/R128, one open nonborrowed chain, nine links and marked shortfalls 3+15. The heavy chain occupies zero-based position 1 and has 26 holes. Reversal addresses the corresponding mirror position.

| Light, heavy holes | Arithmetic profiles | Relative exterior joins | Disjoint joins | Excluded by reach | Excluded by integer proof |
|---|---:|---:|---:|---:|---:|
| (6,26) | 9,554 | 5,040,000 | 1,184 | 944 | 240 |
| (8,26) | 9,044 | 5,443,200 | 480 | 336 | 144 |

The literal and bitset exterior traversals agree. Two independently implemented reachability traversals agree on every orbit and multiplicity. The remaining 26 orbits fail exact integer inequalities on the 42-row budget; the checker re-derives each graph and verifies the strict inequality. The three pairs (10,26), (12,26), and (14,26) are not covered. The unrestricted lower bound is unchanged.

In a full checkout, run `sha256sum -c SHA256SUMS && python3 verify.py` here with Python 3 and Node.js. This replays the exact checks without an optimizer.
