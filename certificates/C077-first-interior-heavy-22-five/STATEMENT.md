# C077: Five first-interior heavy-22 exterior exclusions

Scope: cost-137 W102/V35, H48/R128, one open nonborrowed chain, nine links and marked shortfalls 3+15. The heavy chain occupies zero-based position 1 and has 22 holes. Reversal addresses the corresponding mirror position.

| Light, heavy holes | Arithmetic profiles | Right exteriors | Relative joins | Disjoint joins |
|---|---:|---:|---:|---:|
| (6,22) | 4,474 | 0 | 0 | 0 |
| (8,22) | 6,916 | 0 | 0 | 0 |
| (10,22) | 9,374 | 32 | 2,257,920 | 0 |
| (12,22) | 8,556 | 64 | 3,225,600 | 0 |
| (16,22) | 2,966 | 352 | 5,322,240 | 0 |

The literal and bitset traversals agree. The first two pairs have no right exterior. For the other three, every relative placement of the left exterior repeats a rotation class across the two sides. None reaches a middle-row check.

Together with the [legacy (0,22) exclusion](../../research/dot/residual17-w102-315-first-interior.md), [(2,22) in C032](../C032-first-interior-right-obstructions/STATEMENT.md), and [(4,22) in C033](../C033-first-interior-right-obstructions/STATEMENT.md), this covers eight of the nine arithmetic-supported heavy-22 pairs in this slice. The case (14,22) is not covered. The unrestricted lower bound is unchanged.

In a full checkout, run `sha256sum -c SHA256SUMS && python3 verify.py` here with Python 3 and Node.js. The verifier rebuilds all five uncapped exterior censuses without an optimizer.
