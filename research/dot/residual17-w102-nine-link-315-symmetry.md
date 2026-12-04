# Four more W102 even 3 + 15 endpoint exclusions

This continues the [boundary-dual proof](residual17-w102-nine-link-315-boundary-dual.md). Scope: one nonborrowed open kernel, nine weight-four links, 48 holes, value 35, 128 rows, two even-hole chains of shortfalls 3 and 15, and the shortfall-15 chain at an endpoint. This proof covers the following additional pairs of marked chain hole counts:

| Shortfall-3, shortfall-15 holes | Normalized exteriors | Distinct raw masks | Symmetry representatives | Unreachable class | Boundary row proof | Phase-flow proof |
|---|---:|---:|---:|---:|---:|---:|
| 8, 34 | 512 | 23 | 14 | 3 | 11 | 0 |
| 10, 32 | 768 | 42 | 24 | 5 | 19 | 0 |
| 8, 36 | 896 | 20 | 10 | 4 | 2 | 4 |
| 10, 36 | 256 | 4 | 2 | 0 | 0 | 2 |

## Symmetry and phase flow

Both exterior searches agree on all exact masks and multiplicities. Every allowable weight-four seam into the exterior is fixed by its normalized first three symbols in order. A longer overlap cannot coexist with the exact three-symbol overlap because the symbols in a permutation are distinct. Relabeling the other four symbols therefore preserves admissible boundary phases. The verifier checks that all 24 relabelings preserve the class map, allowed starts and every tagged phase edge, then chooses the least mask in each orbit. It checks all resulting representatives; their multiplicities account for all exterior arrangements.

For reachability and boundary row weights use the proofs linked above. The stronger **phase-flow** witness assigns integer class weights and integer potentials to each phase at row starts and ends, in the backwards phase graph. For a row from q to p, its class weight plus alpha(q)+beta(p) must be at most P. For every enabled seam from p to q, beta(p)+alpha(q) must be nonnegative. At permitted initial phases require alpha at least s, and at terminal phases beta at least t. Summing the row inequalities over a putative completion gives sum(class weights)+s+t at most P times the number of rows. A checked strict inequality in the opposite direction excludes it. This composes the row bounds with the actual phase transitions instead of merely requiring that each end has some possible neighbor. The six phase-flow masks were not excluded by the boundary row optimization.

The numerical optimizer is not used by the verifier. The certificates and sparse encodings are checked as exact integers. The checker rebuilds reachability, every possible row prefix and every eligible seam, and rejects changed terminal constants.

```sh
node research/dot/verify-residual17-w102-nine-link-315-symmetry.js capD.txt
```

Use the same pinned input table and inherited cap files as the preceding proof. Optional arguments `a`, `b`, `c` select the first, second or final two cases, respectively. Including the earlier pairs, 15 of 38 exterior-supported endpoint hole pairs are excluded in this profile. The other endpoint pairs and the interior positions are not covered. The unrestricted interval remains 5,901–5,905.
