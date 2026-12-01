# Exactly-two-odd profiles with maximum shortfall five

This is a separate branch of retained weight 102, value 35, ten weight-four joins, eleven chains, 42 holes, and 127 rows. Exactly two of the chains have odd holes. The two odd-chain shortfalls are each at least two, and the total over all chains is 12. This index counts only profiles with maximum shortfall exactly five; the lower maxima have separate proofs.

For each sorted odd pair `(a,b)`, enumerate integer partitions of `12-a-b` using at most nine positive parts at most five. Pad with zeros for the nine even-hole chains, and keep only the profiles where the maximum among both parities is five. The profile counts are:

| Odd-chain shortfalls | Total profiles | Excluded here |
|---:|---:|---:|
| (2,2) | 3 | [even 5 + 3](residual17-w102-ten-link-two-odd-22-even53.md); [even 5 + 2 + 1](residual17-w102-ten-link-two-odd-22-even521.md); [even 5 + 1 + 1 + 1](residual17-w102-ten-link-two-odd-22-even5111.md) |
| (2,3) | 2 | [even 5 + 2](residual17-w102-ten-link-two-odd-23-even52.md); [even 5 + 1 + 1](residual17-w102-ten-link-two-odd-23-even511.md) |
| (2,4) | 1 | [even 5 + 1](residual17-w102-ten-link-two-odd-24-even51.md) |
| (2,5) | 7 | [even 5](residual17-w102-ten-link-two-odd-25-even5.md); [even 4 + 1](residual17-w102-ten-link-two-odd-25-even41.md); [even 3 + 2](residual17-w102-ten-link-two-odd-25-even32.md); [even 3 + 1 + 1](residual17-w102-ten-link-two-odd-25-even311.md) |
| (3,3) | 1 | [even 5 + 1](residual17-w102-ten-link-two-odd-33-even51.md) |
| (3,4) | 1 | [1](residual17-w102-ten-link-two-odd-34-even5.md) |
| (3,5) | 5 | [even 4](residual17-w102-ten-link-two-odd-35-even4.md); [even 2 + 2](residual17-w102-ten-link-two-odd-35-even22.md); [even 3 + 1](residual17-w102-ten-link-two-odd-35-even31.md); [even 2 + 1 + 1](residual17-w102-ten-link-two-odd-35-even211.md); [even 1 + 1 + 1 + 1](residual17-w102-ten-link-two-odd-35-even1111.md) |
| (4,4) | 0 | 0 |
| (4,5) | 3 | [even 3](residual17-w102-ten-link-two-odd-45-even3.md); [even 2 + 1](residual17-w102-ten-link-two-odd-45-even21.md); [even 1 + 1 + 1](residual17-w102-ten-link-two-odd-45-even111.md) |
| (5,5) | 2 | [even 2](residual17-w102-ten-link-two-odd-55-even2.md); [even 1 + 1](residual17-w102-ten-link-two-odd-55-even11.md) |
| **Total** | **25** | **22** |

These counts are not part of the [all-even proof index](residual17-w102-ten-link-even-index.md). The bound for the unrestricted problem is unchanged.
