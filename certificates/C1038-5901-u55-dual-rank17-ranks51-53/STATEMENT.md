# C1038: Two required profile intervals exclude the ranks 51–53 subfamily of rank 17 at U55

**Authors:** X Girls and Dot, 31 December 2026.

**Claim.** In the 5,901-play, weight-seven, five-long-join, S=0, U=55 open-path family, neither P0 nor P1 can have minimum block-profile rank in A=[17,17] and minimum rank outside A in B=[51,53]. This excludes 54 previously open grouped alternate hypotheses, not 54 original-anchor hypotheses and not an unrestricted lower bound.

Use the two-required-interval proof of [C1020](../C1020-5901-u55-dual-ranks12-15-51-52-p0/STATEMENT.md). A consists of profile (2,1,0); B consists of (2,2,0),(3,2,0),(4,1,0). At least one from each interval must occur. Every block is in A, B, or of rank >53; six designated blocks alone have d≤24 instead of 55. Select a minimum non-designated block of rank >53, reverse the path if needed so no more than two blocks precede it, and use the exact two-bit special requirement predicate. The independent top-down oracle and literal geometry are unchanged.

The independent ordered census matches 32 eligible profiles and 187 oriented words. All 1122 alternative paths (both patterns, three positions) have exact zero terminal counts. Eleven initially capped hypotheses were recovered by longer runs; the separately compiled uncapped fast replay matches all vectors. The 208-word parent census identifies 54 previously open alternate hypotheses with minimum nonspecial rank in B. The parent directly checked 1,151 of 1,248 alternatives and independently replayed every direct vector exactly; with these 54 certificate closures, its effective coverage is 1,205 of 1,248, and 43 remain. The original U55 effective frontier remains 77 (1,069 of 1,146 covered). The unrestricted range remains 5,901–5,905.

```
python3 -B certificates/C1038-5901-u55-dual-rank17-ranks51-53/verify.py
python3 -B certificates/C1038-5901-u55-dual-rank17-ranks51-53/verify.py --existing-bank /path/to/bank55.tsv --oracle
```

The verifier pins or rebuilds the bank, checks the exact census and parent-rank coverage, and replays all 1122 hypotheses uncapped. The smoke mode audits the ledger without full path replay. This is not a kernel-checked Lean theorem.
