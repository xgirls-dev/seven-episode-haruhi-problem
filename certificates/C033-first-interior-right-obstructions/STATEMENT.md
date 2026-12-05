# C033: Five more first-interior right-exterior obstructions

In the cost-137 W102/V35, H48/R128 slice with the heavy chain at zero-based position 1, **none** of the following light/heavy hole counts has a legal right exterior:

| Light, heavy holes | Arithmetic profiles |
|---|---:|
| (8,18) | 1,718 |
| (6,20) | 2,010 |
| (4,22) | 2,032 |
| (2,24) | 2,032 |
| (12,16) | 1,314 |

Across all 9,106 profiles, the two exact traversals agree that no right block can be assembled without repeating a rotation class. No completion is possible without such a block. The nearby (0,26) pair is not covered by this certificate.

Run `sha256sum -c SHA256SUMS && python3 verify.py` here with Python 3 and Node.js. The verifier rebuilds the profiles and right-block search from pinned inputs and rejects capped runs. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This does not improve the unrestricted lower bound.
