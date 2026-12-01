# Complete fixed W90 and W96 value-35 lanes at 36 holes

In the [cost-137 standard-configuration search](u25-global-5902-coverage.md), each of the following **single nonborrowed open** retained sequence targets is impossible, irrespective of its missing-class completion:

| Weight | Retained value | Weight-four links | Chains | Holes | Rows |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 90 | 35 | 9 | 10 | 36 | 116 |
| 96 | 35 | 10 | 11 | 36 | 121 |

This is a complete exclusion within these two exact lanes, not all of cost 137 or an exclusion of 5,904 in the unrestricted playlist problem.

## The typed ledger

A chain with h holes and r rows has shortfall `5+2h−r`. For either target the sum of these shortfalls is six. Single-chain caps make every shortfall nonnegative, with shortfall at least two at odd h. Accordingly the number of odd-hole chains is even and is either zero or two. The zero-odd case consists of the eleven partitions of six into even-hole marked parts. The two-odd case consists of the five allocations of two positive parts of size at least two, with remaining positive even-hole parts. All other chains are even and saturated.

| Group | Quotas | Proof |
| --- | ---: | --- |
| e6 | 1 | [Single mark](residual17-w96-single-mark.md) |
| All two-odd | 5 | [Two odd](residual17-w96-two-odd.md) |
| e3+e3, e4+e2, e5+e1 | 3 | [Two even marks](residual17-w96-even-two-mark.md) |
| e4+e1+e1, e3+e2+e1 | 2 | [Mixed three](residual17-w96-mixed-three-mark.md) |
| e2+e2+e2 | 1 | [Equal three](residual17-w96-even-three-equal.md) |
| e3+e1+e1+e1 | 1 | [Mixed four](residual17-w96-even-four-mixed.md) |
| e2+e2+e1+e1 | 1 | [Balanced four](residual17-w96-even-four-balanced.md) |
| e2+e1+e1+e1+e1 | 1 | [Five marks](residual17-w96-e21111.md) |
| Six e1 marks | 1 | Final replay below |

The first fourteen use exact W96 searches with no W96-only endpoint restriction. For W90 each of these proofs checks that no ten-chain prefix uses all marks with the required resources, so one may pad arithmetically with a saturated zero-hole chain without assuming a physical seam. The last two instead test both targets directly. Their two eligibility flags check each target's own chain count, remaining holes, and permitted endpoint sizes.

## Final six-mark replay

The marked-resource reversal includes every geometry or its reverse. For e1+e1+e1+e1+e1+e1, its first mark's hole count gives one of six possible tokens: `0,2,4,6,8,10`. These are covered by four disjoint exact shards.

| First tokens | W90 visits | W96 visits | Union visits |
| --- | ---: | ---: | ---: |
| 0 | 138,492 | 303,809 | 303,809 |
| 2 | 138,366 | 307,099 | 307,099 |
| 4 | 123,347 | 253,708 | 253,708 |
| 6, 8, 10 | 55,847 | 98,243 | 98,243 |

Each entry compares relative-link masks with all-24 literal seams and actual spelled class occupancies. Both depths and post-mark depths agree. There is no candidate or cap in any shard. Counts of pre-mark prefixes can overlap between shards.

Consequently no W91 or W97 open value-35 kernel with 37 holes and the corresponding nine or ten links can have a **deletable** five-block row: the [proved bypass](residual17-five-block-bypass.md) would give one of these closed lanes. A lone five-block row in a chain that would disappear is not covered by that conclusion. The unrestricted 5,901–5,905 interval remains unchanged.

```sh
node research/dot/verify-residual17-w96-e111111.js capD.txt
node research/dot/verify-residual17-w90-w96-coverage.js
```

The first command replays the final geometry (optional shard index 0–3). The second checks the typed coverage and every arithmetic transfer or direct-target certificate without rerunning the older, larger geometry searches.
