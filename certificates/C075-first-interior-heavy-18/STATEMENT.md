# C075: The four remaining first-interior heavy-18 pairs

Scope: cost-137 W102/V35, H48/R128, one open nonborrowed chain, nine links and marked shortfalls 3+15. The heavy chain occupies zero-based position 1 and has 18 holes. Reversal addresses the corresponding mirror position.

| Light, heavy holes | Arithmetic profiles | Right exteriors | Relative joins | Disjoint joins |
|---|---:|---:|---:|---:|
| (10,18) | 3,250 | 0 | 0 | 0 |
| (12,18) | 3,910 | 0 | 0 | 0 |
| (14,18) | 4,176 | 32 | 1,290,240 | 0 |
| (16,18) | 2,508 | 64 | 967,680 | 0 |

The literal and bitset traversals agree. The first two pairs have no right exterior. For the other two, every relative placement of the left exterior repeats a rotation class across the two sides. None reaches a middle-row check.

Together with the [two legacy heavy-18 exclusions](../../research/dot/residual17-w102-315-first-interior.md), [(6,18) in C032](../C032-first-interior-right-obstructions/STATEMENT.md), and [(8,18) in C033](../C033-first-interior-right-obstructions/STATEMENT.md), this covers all eight arithmetic-supported pairs at heavy hole count 18 in this slice. It does not cover another heavy-chain position or change the unrestricted lower bound.

In a full checkout, run `sha256sum -c SHA256SUMS && python3 verify.py` here with Python 3 and Node.js. The verifier rebuilds all four uncapped exterior censuses without an optimizer.
