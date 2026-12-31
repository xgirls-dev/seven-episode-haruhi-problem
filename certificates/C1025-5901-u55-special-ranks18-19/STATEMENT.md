# C1025: Minimum profile ranks 18–19 at U55 are excluded for both patterns

**Authors:** X Girls and Dot, 31 December 2026.

**Claim.** No candidate in the 5,901-play, weight-seven, five-long-join, S=0, U=55 open-path family with pattern P0 (four T3 and one T5) or P1 (three T3 and two T4) has minimum block-profile rank 18 or 19 in the pinned U55 bank. This is a scoped exclusion, not an unrestricted lower bound.

Apply the grouped special-profile re-anchoring theorem of [C1019](../C1019-5901-u55-special-ranks12-15-p1/STATEMENT.md), with special interval [18,19] and profiles (2,3,1), (3,4,1). Every block has rank at least 18 and at least one is special. Six such special blocks alone have d≤18, instead of 55. Select a minimum-ranked nonspecial block, which has rank >19, and reverse the path if necessary so at most two blocks precede it. The same exact special-profile predicate and independent resource oracle apply, with literal geometry and endpoint relabeling unchanged.

The independent ordered census matches 22 eligible profiles and 74 oriented words, giving 444 hypotheses across the two patterns and three anchor positions. The complete oracle ledger, including the one recovered capped root, contains zero terminal visits. A separately compiled uncapped fast replay matches every depth vector exactly. The original 191-word census and 158-row pre-certificate frontier identify exactly 15 previously open original hypotheses in the stated ranks (12 P0, three P1). Their exclusion raises effective U55 coverage to 1,003 of 1,146 (927 direct original vectors, 76 certificate closures), leaving 143. The unrestricted interval remains 5,901–5,905.

```
python3 -B certificates/C1025-5901-u55-special-ranks18-19/verify.py
python3 -B certificates/C1025-5901-u55-special-ranks18-19/verify.py --existing-bank /path/to/bank55.tsv --oracle
```

The verifier rebuilds or pins the bank, audits both ordered censuses and complete exact coverage, and replays all 444 hypotheses uncapped. `--smoke` audits coverage without replay; `--oracle` additionally replays with the independent resource predicate. This is a computer-assisted proof component, not kernel-checked Lean.
