# Three two-mark even quotas at W96 and W90

This covers the three even-only positive-shortfall multisets with exactly two marks in the [W96 ten-link lane](residual17-w96-two-odd.md): a nonborrowed open sequence of 11 chains, 36 holes and 121 rows, with retained weight 96 and retained value 35. Its total shortfall is six. Writing `ed` for an even-hole chain of shortfall d, the three quotas are e3+e3, e4+e2 and e5+e1. All other chains in each quota are saturated.

The exact [typed-quota method](residual17-w96-two-odd.md) regenerates every normalized local chain, both with and without intermediate interval-cap pruning. It checks the resource table by bitset and independent set convolution. At each link the bit mode uses pair-compatible relative seams and exact occupancy masks. The literal mode tries all 24 exact continuations, checks their coordinate occupancies, and rebuilds each passing physical footprint from its actual spelling.

| Quota | Normalized chains | Visited per replay | Deepest prefix after both marks |
| --- | ---: | ---: | ---: |
| e3 + e3 | 84 | 686,465 | 8 |
| e4 + e2 | 264 | 1,694,124 | 9 |
| e5 + e1 | 727 | 1,925,964 | 9 |

The two modes agree at each depth and after both marks. All 4,306,553 visited states per mode are exhausted with no complete sequence or cap. This makes no assumption about completing the missing classes.

## Consequences

- All three quotas also fail at ten chains with 32, 34 or 36 holes: a virtual saturated suffix chain of 4, 2 or 0 holes would give an arithmetic prefix of this replay, but there is no depth ten once both marks are present. At 36 holes this excludes the corresponding W90, nine-link, value-35 sequences.
- For e3+e3 the prefix depth is at most eight after both marks, so the same argument excludes nine chains with any even hole total from 28 through 36. At 36 holes this is the W84, eight-link, value-35 sequence.
- Combining these cases, the [single-mark proof](residual17-w96-single-mark.md) and the [two-odd proof](residual17-w96-two-odd.md), an unexcluded candidate in either fixed W96 ten-link or W90 nine-link value-35 lane must have **all chains even-hole and at least three positive shortfalls**. Seven typed quotas remain in each lane. This does not assert anything about other cost-137 lanes or change the unrestricted bound.

```sh
node research/dot/verify-residual17-w96-even-two-mark.js capD.txt
```

The checker verifies the pinned capD digest, the three quota types and both exact depth certificates.
