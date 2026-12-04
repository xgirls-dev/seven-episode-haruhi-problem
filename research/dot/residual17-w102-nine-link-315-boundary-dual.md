# Seven more endpoint exclusions for the W102 even 3 + 15 profile

This continues the [four endpoint exclusions](residual17-w102-nine-link-315-endpoint-cells.md). The scope is the same fixed open, nonborrowed, nine-link kernel with 48 holes, 128 rows, and even shortfall-3 and shortfall-15 chains. The shortfall-15 chain is at an endpoint, oriented first by reversal. Here the additional excluded hole pairs are:

| Holes (shortfall 3, shortfall 15) | Exteriors | Distinct masks | Unreachable class |
|---|---:|---:|---:|
| 2, 28 | 8 | 2 | 0 |
| 2, 30 | 16 | 4 | 0 |
| 8, 28 | 128 | 6 | 0 |
| 0, 32 | 140 | 24 | 0 |
| 10, 30 | 416 | 24 | 9 |
| 6, 30 | 608 | 52 | 6 |
| 8, 32 | 672 | 28 | 4 |

The two exterior scans compare every mask and multiplicity. The replay requires exactly the corresponding certificates: no mask may be omitted, duplicated or attached to a different pair. The 121 masks not excluded by unreachable classes have checked integer row-weight certificates. Counts refer to this scope, not to full playlists.

## First- and last-row budgets

Use the exact backwards phase graph and row catalogue from the preceding endpoint proof. For a reachable row beginning in phase q, a previous backwards row is possible only if q has a reachable weight-three predecessor in the backwards graph with a class outside this row. If no such predecessor exists, the row must be first and q must be one of the allowed start phases. Otherwise a non-start row with no predecessor can be discarded. The same reasoning at the other end marks a row that must be last if it has no reachable weight-three successor outside the row.

Let P be a positive integer, A and B nonnegative integer allowances, and w(c) a nonnegative integer assigned to each uncovered class. Every reachable row is checked to have weight at most P, plus A if first-only and B if last-only. In a valid completion at most one row needs each allowance, including if the same row needs both. Thus the checker can exclude the complement whenever the sum of w over its classes is greater than P times its required number of rows plus A+B. The stored weights were suggested by linear optimization; only exact integer checking is used at replay. The first three hole pairs use A=B=0. The last four use tighter boundary-aware certificates; ordinary row-weight certificates were also found for those masks.

## Replay

Run from the repository root with [Halfar's pinned capD.txt](https://github.com/jhalfar/superpermutations/blob/f6716b9c35e868cc971fa0cac030f60aab942837/proofs/n7_5901/table/capD.txt):

```sh
node research/dot/verify-residual17-w102-nine-link-315-boundary-dual.js capD.txt
```

Optional third argument `small` or `boundary` selects the first three or last four rows. Sparse weights encode each class's two base-36 index digits followed by its base-36 positive weight. The verifier reconstructs the exterior masks and reachable rows rather than trusting the numerical solver. Combining with the previous four pairs leaves 27 of the 38 exterior-supported endpoint pairs, and all four interior positions, open in this profile. No unrestricted bound changes: 5,901–5,905 plays.
