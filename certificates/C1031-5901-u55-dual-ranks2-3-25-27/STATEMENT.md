# C1031: Two required profile intervals exclude the ranks 25–27 subfamily of ranks 2–3 at U55

**Authors:** X Girls and Dot, 31 December 2026.

**Claim.** In the 5,901-play, weight-seven, five-long-join, S=0, U=55 open-path family, neither P0 nor P1 can have minimum block-profile rank in A=[2,3] and minimum rank outside A in B=[25,27]. This excludes 11 previously open grouped alternate hypotheses, not 11 original-anchor hypotheses and not an unrestricted lower bound.

Use the two-required-interval proof of [C1020](../C1020-5901-u55-dual-ranks12-15-51-52-p0/STATEMENT.md). A consists of profiles (0,1,0),(0,2,0); B consists of (6,3,2),(7,9,4),(8,3,1). At least one from each interval must occur. Every block is in A, B, or of rank >27; six designated blocks alone have d≤48 instead of 55. Select a minimum non-designated block of rank >27, reverse the path if needed so no more than two blocks precede it, and use the exact two-bit special requirement predicate. The independent top-down oracle and literal geometry are unchanged.

The independent ordered census matches 19 eligible profiles and 69 oriented words. All 414 alternative paths (both patterns, three positions) have exact zero terminal counts. The independently compiled uncapped fast replay matches all vectors; no oracle row was capped. The 188-word parent census identifies 11 previously open alternate hypotheses with minimum nonspecial rank in B. The parent directly checked 975 of 1,128 alternatives; with 88 earlier C1028/C1029 closures and these 11 additional certificate closures, its effective coverage is 1,074 of 1,128, and 54 remain. The original U55 effective frontier is unchanged by this nested certificate. The unrestricted range remains 5,901–5,905.

```
python3 -B certificates/C1031-5901-u55-dual-ranks2-3-25-27/verify.py
python3 -B certificates/C1031-5901-u55-dual-ranks2-3-25-27/verify.py --existing-bank /path/to/bank55.tsv --oracle
```

The verifier pins or rebuilds the bank, checks the exact census and parent-rank coverage, and replays all 414 hypotheses uncapped. The smoke mode audits the ledger without full path replay. This is not a kernel-checked Lean theorem.
