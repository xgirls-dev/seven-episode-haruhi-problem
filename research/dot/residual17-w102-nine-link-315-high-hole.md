# Four more W102 even 3 + 15 endpoint exclusions

This continues the [symmetry and phase-flow proof](residual17-w102-nine-link-315-symmetry.md). The scope is one nonborrowed open kernel with nine weight-four links, 48 holes, value 35, 128 rows, and two even-hole chains of shortfalls 3 and 15. The shortfall-15 chain is at an endpoint. The two hole counts below are listed in shortfall order.

| Holes | Normalized exteriors | Raw masks | Symmetry representatives | Unreachable class | Boundary row weights | Phase flow |
|---|---:|---:|---:|---:|---:|---:|
| 6, 32 | 592 | 72 | 46 | 4 | 42 | 0 |
| 6, 34 | 3424 | 181 | 112 | 17 | 95 | 0 |
| 4, 32 | 856 | 62 | 38 | 9 | 29 | 0 |
| 4, 42 | 512 | 8 | 4 | 0 | 0 | 4 |

The verifier regenerates the geometry in two modes, checks the complete multiplicity map, and quotients masks by the 24 relabelings preserving the ordered boundary triple. It requires a checked certificate for each representative. In the (4, 42) case no representative was excluded by the earlier boundary-row optimization. All four are excluded by the phase-flow inequalities. The compact, exact integer tests for the four representative masks are 4736 > 4662, 1953 > 1924, 22425 > 22422, and 74513 > 74222 after each certificate's own integer scaling. The verifier checks every row, seam and boundary inequality; optimizer statuses are not inputs to the proof.

```sh
node research/dot/verify-residual17-w102-nine-link-315-high-hole.js capD.txt
```

Use the same pinned capD, overlay, and budget-six inputs as in the preceding proof. Optional arguments `a`, `b`, or `c` select the first, second, or final two pairs respectively. There are now 19 of 38 exterior-supported endpoint pairs excluded in this profile. This neither exhausts the other pairs and interior positions nor improves the overall 5,901–5,905 interval.
