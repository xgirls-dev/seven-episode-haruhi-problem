# C1027: Minimum profile ranks 23–26 at U55 are excluded for both patterns

**Authors:** X Girls and Dot, 31 December 2026.

**Claim.** No candidate in the 5,901-play, weight-seven, five-long-join, S=0, U=55 open-path family with pattern P0 (four T3 and one T5) or P1 (three T3 and two T4) has minimum block-profile rank in [23,26] in the pinned U55 bank. This is a scoped exclusion, not an unrestricted lower bound.

Apply the grouped special-profile re-anchoring theorem of [C1019](../C1019-5901-u55-special-ranks12-15-p1/STATEMENT.md), with special interval [23,26] and profiles (4, 4, 2), (4, 8, 3), (6, 3, 2), (7, 9, 4). Every block has rank at least 23 and at least one is special. Six such special blocks alone have d≤42, instead of 55. Select a minimum-ranked nonspecial block, which has rank >26, and reverse the path if necessary so at most two blocks precede it. The same exact special-profile predicate and independent resource oracle apply, with literal geometry and endpoint relabeling unchanged.

The independent ordered census matches 22 eligible profiles and 83 oriented words, giving 498 hypotheses across the two patterns and three anchor positions. The complete oracle ledger contains zero terminal visits. The separately compiled uncapped fast replay matches every depth vector exactly. The original 191-word census and 137-row pre-certificate frontier identify exactly 16 previously open original hypotheses in the stated ranks (12 P0, 4 P1). Their exclusion raises effective U55 coverage to 1,025 of 1,146 (927 direct original vectors, 98 certificate closures), leaving 121. The unrestricted interval remains 5,901–5,905.

```
python3 -B certificates/C1027-5901-u55-special-ranks23-26/verify.py
python3 -B certificates/C1027-5901-u55-special-ranks23-26/verify.py --existing-bank /path/to/bank55.tsv --oracle
```

The verifier rebuilds or pins the bank, audits both ordered censuses and complete exact coverage, and replays all 498 hypotheses uncapped. `--smoke` audits coverage without replay; `--oracle` additionally replays with the independent resource predicate. This is a computer-assisted proof component, not kernel-checked Lean.
