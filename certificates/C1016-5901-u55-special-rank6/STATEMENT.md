# C1016: The rank-six minimum-profile branch at deficit 55 is excluded

**Authors:** X Girls and Dot, 31 December 2026.

**Claim.** There is no candidate in the 5,901-play, weight-seven, five-long-join, S=0, U=55 open-path family whose least-ranked block profile in the pinned U55 bank is (d,e,q)=(1,6,0), rank 6. In particular the two previously open original anchor hypotheses (P0, position 2, root 0) and (P1, position 0, root 0) are excluded. This is a scoped, computer-assisted exclusion, not a new unrestricted lower bound; the overall range remains 5,901–5,905.

## Exhaustive re-anchoring theorem

Use the repeat-free and class-disjoint six-open-block reduction and resource totals U=55, E=15, Q=5, with five long joins of either pattern P0 (four T3 and one T5) or P1 (three T3 and two T4). See the [U55 continuation](../../continuation/w7d5-55-anchor-progress.md) and [zero-profile re-anchoring theorem](../../continuation/w7d5-55-zero-anchor.md). Rank is the ordered profile-frequency rank over the exact pinned target-filtered bank; each block word belongs to exactly one profile.

Suppose a feasible path has minimum rank S=6. It has at least one block of that special profile and no block of smaller rank. Not all six blocks can be special: 6*1 is not 55. Choose a minimum-rank non-special block (rank r>S) as anchor, reversing the path if necessary so at most two of the other five blocks are to its left. Reversal preserves join multiset, block resource totals, and class-disjointness; the independent census confirms closure of the alternate anchor words under literal reversal. Every other block has either rank S or rank at least r. We require at least one special block among those five.

For n remaining blocks, residual resources d,e,q, and flag b in {0,1} indicating the requirement for a yet-unseen special block, let (a0,e0,q0)=(1,6,0). The exact resource reachability predicate is
```
exists z in [b,n]:
    d-z*a0 >= 0, e-z*e0 >= 0, q-z*q0 >= 0
    bestMin[n-z][d-z*a0][e-z*e0][q-z*q0] >= r
```
where bestMin denotes the largest attainable minimum profile rank among the specified number of blocks using exact d,e and at most q. The z special blocks consume their exact profile resources, while the other blocks must have rank at least r; the unrestricted resource test is necessary but not sufficient for a geometric completion. Choosing a special block clears b; choosing a non-special block preserves it. Direct geometric search still tests every permitted literal transition, the reversal/endpoint frame mapping, resource bounds, and disjoint occupied classes. At terminal depth b must be false. The resource and prefix caches distinguish the flag. The search never discards other allowed words of the special profile.

Independently reconstructing the alternative anchor census from the pinned 6,016,133-word bank gives 11 eligible profiles, 24 oriented anchor words, and 144 possible pattern/position/word hypotheses. This is exhaustive for the union of the six original rank-six root-0 hypotheses, not an alternate visit vector for any one original root. No fabricated rows are added to the original ledger.

## Exact replay

All 144 alternate hypotheses completed with zero terminal paths, once with the independent top-down resource oracle enabled at each feasibility call and again using the separately compiled fast checker. Every exact depth vector matched. The independent ordered census and complete ledger auditor also match.

| Pattern | Anchor position | Completed | Terminal paths |
|---:|---:|---:|---:|
| 0 | 0 | 24 | 0 |
| 0 | 1 | 24 | 0 |
| 0 | 2 | 24 | 0 |
| 1 | 0 | 24 | 0 |
| 1 | 1 | 24 | 0 |
| 1 | 2 | 24 | 0 |

The previous original ledger already contained four exact rank-six root-0 rows; the remaining two are closed by this theorem. The unchanged direct ledger contains 927 rows, with two additional original hypotheses now excluded by this certificate (929 of 1,146 covered). The rest of U55 remains open.

## Reproduction

```sh
# Build the pinned U55 bank, audit the census, run all 144 exact searches.
python3 -B certificates/C1016-5901-u55-special-rank6/verify.py
# Reuse an independently built, SHA-256-pinned bank for the same audit and replay.
python3 -B certificates/C1016-5901-u55-special-rank6/verify.py --existing-bank /path/to/bank55.tsv
# Include a separate top-down resource oracle replay and compare every vector.
python3 -B certificates/C1016-5901-u55-special-rank6/verify.py --existing-bank /path/to/bank55.tsv --oracle
```

This certificate is not a kernel-checked Lean theorem. The verifier uses the included literal checker, pinned existing geometry header, the independent census audit, and uncapped searches. An existing bank is accepted only if its bytes match the pinned digest; the default uses the existing U55 bank builder. Hashes are in SHA256SUMS.
