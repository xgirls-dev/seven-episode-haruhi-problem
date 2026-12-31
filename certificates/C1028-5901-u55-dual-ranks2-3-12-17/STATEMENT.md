# C1028: Two required profile intervals exclude the ranks 12–17 subfamily of ranks 2–3 at U55

**Authors:** X Girls and Dot, 31 December 2026.

**Claim.** In the 5,901-play, weight-seven, five-long-join, S=0, U=55 open-path family, neither P0 nor P1 can have minimum block-profile rank in A=[2,3] and minimum rank outside A in B=[12,17]. This excludes 34 previously open grouped alternate hypotheses, not 34 original-anchor hypotheses and not an unrestricted lower bound.

Use the two-required-interval proof of [C1020](../C1020-5901-u55-dual-ranks12-15-51-52-p0/STATEMENT.md). A consists of profiles (0,1,0),(0,2,0); B consists of (1,2,0),(1,3,0),(1,4,0),(1,5,0),(1,6,1),(2,1,0). At least one from each interval must occur. Every block is in A, B, or of rank >17; six designated blocks alone have d≤12 instead of 55. Select a minimum non-designated block of rank >17, reverse the path if needed so no more than two blocks precede it, and use the exact two-bit special requirement predicate. The independent top-down oracle and literal geometry are unchanged.

The independent ordered census matches 34 eligible profiles and 123 oriented words. All 738 alternative paths (both patterns, three positions) have exact zero terminal counts. Three initially capped hypotheses were recovered by longer runs; the separately compiled uncapped fast replay matches all vectors. The 188-word parent census identifies 34 previously open alternate hypotheses with minimum nonspecial rank in B. The parent directly checked 975 of 1,128 alternatives; with these 34 separate certificate closures, its effective coverage is 1,009 of 1,128, and 119 remain. The original U55 effective frontier remains 121 (1,025 of 1,146 covered). The unrestricted range remains 5,901–5,905.

```
python3 -B certificates/C1028-5901-u55-dual-ranks2-3-12-17/verify.py
python3 -B certificates/C1028-5901-u55-dual-ranks2-3-12-17/verify.py --existing-bank /path/to/bank55.tsv --oracle
```

The verifier pins or rebuilds the bank, checks the exact census and parent-rank coverage, and replays all 738 hypotheses uncapped. The smoke mode audits the ledger without full path replay. This is not a kernel-checked Lean theorem.
