# C1024: Minimum profile ranks 12–15 at U55 are excluded for pattern P0

**Authors:** X Girls and Dot, 31 December 2026.

**Claim.** There is no candidate in the 5,901-play, weight-seven, five-long-join, S=0, U=55 open-path family with pattern P0 (four T3 and one T5) whose minimum-ranked block profile in the pinned U55 bank is in ranks 12 through 15 inclusive. Together with [C1019](../C1019-5901-u55-special-ranks12-15-p1/STATEMENT.md), this closes the grouped family for both patterns. It is a scoped computer-assisted exclusion, not an unrestricted lower bound.

## Grouped special-profile re-anchoring and nested exclusions

Use the grouped proof of C1019 with the identical checker and independent resource oracle, substituting the P0 join multiset. At least one special block from ranks [12,15] occurs. Six special blocks alone cannot attain d=55. Choose a minimum-ranked nonspecial block, and reverse the path if necessary so at most two blocks precede that anchor. All remaining blocks are special or have rank at least the nonspecial anchor rank. The independent ordered census gives 118 oriented words, hence 354 P0 hypotheses.

The P0 ledger is partitioned into 326 exact direct hypotheses and 28 hypotheses eliminated by the two-required-interval theorem: 12 from rank 51–52 ([C1020](../C1020-5901-u55-dual-ranks12-15-51-52-p0/STATEMENT.md)), nine from rank 53 ([C1021](../C1021-5901-u55-dual-ranks12-15-53-p0/STATEMENT.md)), six from rank 17 ([C1022](../C1022-5901-u55-dual-ranks12-15-17-p0/STATEMENT.md)), and one from rank 27 ([C1023](../C1023-5901-u55-dual-ranks12-15-27-p0/STATEMENT.md)). These four nested theorems exclude every path whose nonspecial minimum lies in their respective intervals. No direct depth vector is fabricated for a nested exclusion. The verifier pins each dependency manifest, checks every included file, and reconciles all nested hypotheses by exact rank and bank offset with the grouped census.

## Exact direct coverage

The 314 earlier direct oracle rows are joined by the last twelve roots of ranks 28 and 55. For these twelve, the independent literal first-target geometry reconstructs 3,366 representatives, accounting for every legal first target under label equivalence and retaining the opposite endpoint when needed. All representatives are exact, including seven recovered by a longer capped retry; no skipped shard is credited. The resulting 12 vectors match a separately compiled uncapped direct replay byte for byte. All 326 direct vectors were independently replayed, and every terminal count is zero.

The verifier checks the original 191-word ordered census and the pinned 182-hypothesis original frontier, then identifies exactly the 24 still-open original P0 hypotheses whose minimum rank is in [12,15]. These are newly excluded by C1024. Taken with C1019's 23 original P1 exclusions, all 47 previously open original hypotheses of minimum rank 12–15 are closed. The original effective U55 coverage is now 988 of 1,146 (927 direct, 61 certificate closures), leaving 158. The overall unrestricted range remains 5,901–5,905.

## Reproduction

```
python3 -B certificates/C1024-5901-u55-special-ranks12-15-p0/verify.py
python3 -B certificates/C1024-5901-u55-special-ranks12-15-p0/verify.py --existing-bank /path/to/bank55.tsv --oracle
```

The default rebuilds or accepts the hash-pinned bank, independently reconstructs both censuses, verifies all representative and nested coverage, replays the 326 direct P0 vectors uncapped, and runs the four nested certificate verifiers. `--oracle` additionally reproduces the direct and nested vectors with independent resource-feasibility checks. `--smoke` performs the census/geometry/coverage and dependency-hash audit without re-running path searches. This is not a kernel-checked Lean theorem.
