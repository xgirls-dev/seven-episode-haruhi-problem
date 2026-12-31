# C1029: Two required profile intervals exclude the ranks 51–53 subfamily of ranks 2–3 at U55

**Authors:** X Girls and Dot, 31 December 2026.

**Claim.** In the 5,901-play, weight-seven, five-long-join, S=0, U=55 open-path family, neither P0 nor P1 can have minimum block-profile rank in A=[2,3] and minimum rank outside A in B=[51,53]. This excludes 54 previously open grouped alternate hypotheses, not 54 original-anchor hypotheses and not an unrestricted lower bound.

Use the two-required-interval proof of [C1020](../C1020-5901-u55-dual-ranks12-15-51-52-p0/STATEMENT.md). A consists of profiles (0,1,0),(0,2,0); B consists of (2,2,0),(3,2,0),(4,1,0). At least one from each interval must occur. Every block is in A, B, or of rank >53; six designated blocks alone have d≤24 instead of 55. Select a minimum non-designated block of rank >53, reverse the path if needed so no more than two blocks precede it, and use the exact two-bit special requirement predicate. The independent top-down oracle and literal geometry are unchanged.

The independent ordered census matches 27 eligible profiles and 140 oriented words. All 840 alternative paths (both patterns, three positions) have exact zero terminal counts. Twelve initially capped hypotheses were recovered by longer runs; the separately compiled uncapped fast replay matches all vectors. The 188-word parent census identifies 54 previously open alternate hypotheses with minimum nonspecial rank in B. The parent directly checked 975 of 1,128 alternatives; with 34 earlier C1028 closures and these 54 additional certificate closures, its effective coverage is 1,063 of 1,128, and 65 remain. The original U55 effective frontier remains 121 (1,025 of 1,146 covered). The unrestricted range remains 5,901–5,905.

```
python3 -B certificates/C1029-5901-u55-dual-ranks2-3-51-53/verify.py
python3 -B certificates/C1029-5901-u55-dual-ranks2-3-51-53/verify.py --existing-bank /path/to/bank55.tsv --oracle
```

The verifier pins or rebuilds the bank, checks the exact census and parent-rank coverage, and replays all 840 hypotheses uncapped. The smoke mode audits the ledger without full path replay. This is not a kernel-checked Lean theorem.
