# C076: The five remaining first-interior heavy-20 pairs

Scope: cost-137 W102/V35, H48/R128, one open nonborrowed chain, nine links and marked shortfalls 3+15. The heavy chain occupies zero-based position 1 and has 20 holes. Reversal addresses the corresponding mirror position.

| Light, heavy holes | Arithmetic profiles | Right exteriors | Relative joins | Disjoint joins |
|---|---:|---:|---:|---:|
| (8,20) | 4,326 | 0 | 0 | 0 |
| (10,20) | 6,314 | 0 | 0 | 0 |
| (12,20) | 7,772 | 32 | 1,612,800 | 0 |
| (14,20) | 6,214 | 64 | 2,580,480 | 0 |
| (16,20) | 3,250 | 580 | 8,769,600 | 0 |

The literal and bitset traversals agree. The first two pairs have no right exterior. For the other three, every relative placement of the left exterior repeats a rotation class across the two sides. None reaches a middle-row check.

Together with the [two legacy heavy-20 exclusions](../../research/dot/residual17-w102-315-first-interior.md), [(4,20) in C032](../C032-first-interior-right-obstructions/STATEMENT.md), and [(6,20) in C033](../C033-first-interior-right-obstructions/STATEMENT.md), this covers all nine arithmetic-supported pairs at heavy hole count 20 in this slice. It does not cover another heavy-chain position or change the unrestricted lower bound.

In a full checkout, run `sha256sum -c SHA256SUMS && python3 verify.py` here with Python 3 and Node.js. The verifier rebuilds all five uncapped exterior censuses without an optimizer.
