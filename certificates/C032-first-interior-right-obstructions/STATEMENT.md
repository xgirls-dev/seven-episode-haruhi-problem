# C032: Five first-interior right-exterior obstructions

In the cost-137 W102/V35, H48/R128 slice with the heavy chain at zero-based position 1, **none** of the following light/heavy hole counts has a legal right exterior:

| Light, heavy holes | Arithmetic profiles |
|---|---:|
| (6,18) | 736 |
| (4,20) | 788 |
| (0,24) | 790 |
| (2,22) | 790 |
| (10,16) | 822 |

The two exact traversals agree: across all 3,926 profiles, no right block can be assembled without repeating a rotation class. Since any completion would contain a legal right block, no left join or middle-chain check is needed.

Run `sha256sum -c SHA256SUMS && python3 verify.py` here with Python 3 and Node.js. The verifier rebuilds the arithmetic profiles and right-block search from the pinned inputs and rejects capped runs. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This rules out only the listed pairs in the stated slice and does not improve the unrestricted lower bound.
