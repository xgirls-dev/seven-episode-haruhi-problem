# C1026: Minimum profile ranks 20–22 at U55 are excluded for both patterns

**Authors:** X Girls and Dot, 31 December 2026.

**Claim.** No candidate in the 5,901-play, weight-seven, five-long-join, S=0, U=55 open-path family with pattern P0 (four T3 and one T5) or P1 (three T3 and two T4) has minimum block-profile rank in [20,22] in the pinned U55 bank. This is a scoped exclusion, not an unrestricted lower bound.

Apply the grouped special-profile re-anchoring theorem of [C1019](../C1019-5901-u55-special-ranks12-15-p1/STATEMENT.md), with special interval [20,22] and profiles (3, 6, 2), (3, 7, 2), (3, 8, 2). Every block has rank at least 20 and at least one is special. Six such special blocks alone have d≤18, instead of 55. Select a minimum-ranked nonspecial block, which has rank >22, and reverse the path if necessary so at most two blocks precede it. The same exact special-profile predicate and independent resource oracle apply, with literal geometry and endpoint relabeling unchanged.

The independent ordered census matches 10 eligible profiles and 27 oriented words, giving 162 hypotheses across the two patterns and three anchor positions. The complete oracle ledger contains zero terminal visits. The separately compiled uncapped fast replay matches every depth vector exactly. The original 191-word census and 143-row pre-certificate frontier identify exactly 6 previously open original hypotheses in the stated ranks (0 P0, 6 P1). Their exclusion raises effective U55 coverage to 1,009 of 1,146 (927 direct original vectors, 82 certificate closures), leaving 137. The unrestricted interval remains 5,901–5,905.

```
python3 -B certificates/C1026-5901-u55-special-ranks20-22/verify.py
python3 -B certificates/C1026-5901-u55-special-ranks20-22/verify.py --existing-bank /path/to/bank55.tsv --oracle
```

The verifier rebuilds or pins the bank, audits both ordered censuses and complete exact coverage, and replays all 162 hypotheses uncapped. `--smoke` audits coverage without replay; `--oracle` additionally replays with the independent resource predicate. This is a computer-assisted proof component, not kernel-checked Lean.
