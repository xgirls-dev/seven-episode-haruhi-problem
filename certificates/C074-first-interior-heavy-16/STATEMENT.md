# C074: The two remaining first-interior heavy-16 pairs

Scope: cost-137 W102/V35, H48/R128, one open nonborrowed chain, nine links and marked shortfalls 3+15. The heavy chain occupies zero-based position 1 and has 16 holes. Reversal addresses the corresponding mirror position.

| Light, heavy holes | Arithmetic profiles | Right exteriors | Relative joins | Disjoint joins |
|---|---:|---:|---:|---:|
| (14,16) | 1,076 | 0 | 0 | 0 |
| (16,16) | 1,542 | 32 | 483,840 | 0 |

The literal and bitset traversals agree. The first pair cannot build a right exterior. The second can, but every relative placement of the left exterior repeats a rotation class across the two sides. Neither pair reaches a middle-row check.

Together with the [three legacy heavy-16 exclusions](../../research/dot/residual17-w102-315-first-interior.md), [(10,16) in C032](../C032-first-interior-right-obstructions/STATEMENT.md), and [(12,16) in C033](../C033-first-interior-right-obstructions/STATEMENT.md), this covers all seven arithmetic-supported pairs at heavy hole count 16 in this slice. It does not cover another heavy-chain position or change the unrestricted lower bound.

In a full checkout, run `sha256sum -c SHA256SUMS && python3 verify.py` here with Python 3 and Node.js. The verifier rebuilds both uncapped exterior censuses without an optimizer.
