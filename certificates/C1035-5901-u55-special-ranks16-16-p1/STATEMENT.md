# C1035: Minimum profile ranks 16–16 at U55 are excluded for pattern P1

**Authors:** X Girls and Dot, 31 December 2026.

**Claim.** No candidate in the 5,901-play, weight-seven, five-long-join, S=0, U=55 open-path family with pattern P1 (three T3 and two T4) has minimum block-profile rank in [16,16] in the pinned U55 bank. This is a scoped exclusion, not an unrestricted lower bound.

Apply the grouped special-profile re-anchoring theorem of [C1019](../C1019-5901-u55-special-ranks12-15-p1/STATEMENT.md), with special interval [16,16] and profiles (1, 6, 1). Every block has rank at least 16 and at least one is special. Six such special blocks alone have d≤6, instead of 55. Select a minimum-ranked nonspecial block, which has rank >16, and reverse the path if necessary so at most two blocks precede it. The same exact special-profile predicate and independent resource oracle apply, with literal geometry and endpoint relabeling unchanged.

The independent ordered census matches 8 eligible profiles and 21 oriented words, giving 63 hypotheses across the three anchor positions of this pattern. The complete oracle ledger contains zero terminal visits. The separately compiled uncapped fast replay matches every depth vector exactly. The original 191-word census and 85-row pre-certificate frontier identify exactly 2 previously open original hypotheses in the stated ranks (0 P0, 2 P1). Their exclusion raises effective U55 coverage to 1,063 of 1,146 (927 direct original vectors, 136 certificate closures), leaving 83. The unrestricted interval remains 5,901–5,905.

```
python3 -B certificates/C1035-5901-u55-special-ranks16-16-p1/verify.py
python3 -B certificates/C1035-5901-u55-special-ranks16-16-p1/verify.py --existing-bank /path/to/bank55.tsv --oracle
```

The verifier rebuilds or pins the bank, audits both ordered censuses and complete exact coverage, and replays all 63 hypotheses uncapped. `--smoke` audits coverage without replay; `--oracle` additionally replays with the independent resource predicate. This is a computer-assisted proof component, not kernel-checked Lean.
