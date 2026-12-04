# Four more W102 even 3 + 15 endpoint exclusions

This continues the [endpoint symmetry and phase-flow proof](residual17-w102-nine-link-315-high-hole.md). The scope is one nonborrowed open kernel with nine weight-four links, 48 holes, value 35, 128 rows, two even-hole chains of shortfalls 3 and 15, and the shortfall-15 chain at an endpoint. The listed hole counts are in shortfall order.

| Holes | Normalized exteriors | Raw masks | Symmetry representatives | Unreachable class | Boundary row weights | Phase flow |
|---|---:|---:|---:|---:|---:|---:|
| 4, 34 | 1120 | 107 | 78 | 10 | 68 | 0 |
| 10, 34 | 1152 | 31 | 16 | 1 | 15 | 0 |
| 0, 34 | 1108 | 127 | 100 | 10 | 84 | 6 |
| 2, 34 | 5048 | 365 | 260 | 13 | 241 | 6 |

The verifier replays both exterior scans, requires the complete mask multiplicity map, checks the 24-relabelling symmetry and validates each representative certificate with integer arithmetic. The twelve phase-flow witnesses were not excluded by the boundary-row optimization. The compressed certificate archive is split in lexicographic part order, decoded and checked by its uncompressed SHA-256 before parsing. That hash protects reproducibility, but does not take the place of the arithmetic checks or coverage audit.

```sh
node research/dot/verify-residual17-w102-nine-link-315-even-34.js capD.txt
```

Use the same pinned capD file, certified overlay, and budget-six input as the previous proof. Optional selectors `a`, `b`, `c` run the first two pairs, (0,34), or (2,34), respectively. Including earlier proofs, 23 of 38 exterior-supported endpoint hole pairs in this profile are now excluded; the other pairs and interior positions remain open. The unrestricted interval remains 5,901–5,905.
