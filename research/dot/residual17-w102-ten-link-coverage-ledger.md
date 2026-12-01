# Coverage ledger for the W102 ten-link lane

This is the fixed retained-weight 102, value-35 lane with ten weight-four links, eleven chains, 42 holes and 127 rows. Its total shortfall is 5 × 11 + 2 × 42 − 127 = 12. Each odd-hole chain needs shortfall at least two. Because the total hole count is even, the number of odd-hole chains can only be 0, 2, 4 or 6.

Count a type by its sorted odd-chain shortfalls and its sorted nonzero even-chain shortfalls; the rest of the eleven chains are even and have zero shortfall. This gives **211 arithmetic profiles**, not 211 permutations or all cases of the seven-episode problem.

| Odd-hole chains | Arithmetic profiles | Proof ledger |
|---:|---:|:---|
| 0 | 76 | [Complete all-even ledger](residual17-w102-ten-link-even-index.md) |
| 2 | 114 | [Max 2](residual17-w102-ten-link-two-odd-small.md), [max 3](residual17-w102-ten-link-two-odd-max3.md), [max 4](residual17-w102-ten-link-two-odd-max4.md), [max 5](residual17-w102-ten-link-two-odd-max5-index.md), [max 6–7](residual17-w102-ten-link-two-odd-middle-index.md), [max 8–10](residual17-w102-ten-link-two-odd-high-index.md) |
| 4 | 20 | [Complete four-odd ledger](residual17-w102-ten-link-four-odd-complete.md) |
| 6 | 1 | [Complete six-odd proof](residual17-w102-ten-link-six-odd.md) |

The open profiles in this lane all have exactly two odd-hole chains. The checker regenerates the typed arithmetic partition independently and reconciles counts with the individual proof ledgers. It does not replay their geometry or change the unrestricted 5,901–5,905 length range. Use the linked replays for the geometric exclusions.

From the repository root:

```sh
node research/dot/verify-residual17-w102-ten-link-coverage-ledger.js
```
