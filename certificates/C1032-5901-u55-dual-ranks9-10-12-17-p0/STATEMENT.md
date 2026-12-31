# C1032: Two required interval ranks 9–10 and 12–17 excluded for P0 at U55

**Authors:** X Girls and Dot, 31 December 2026.

**Claim.** In the 5,901-play, weight-seven, five-long-join, S=0, U=55 open-path family, P0 cannot have minimum block-profile rank in A=[9,10] and minimum rank outside A in B=[12,17]. This excludes 13 previously open grouped alternate hypotheses, not 13 original-anchor hypotheses and not an unrestricted lower bound.

Apply the two-required-interval theorem of [C1020](../C1020-5901-u55-dual-ranks12-15-51-52-p0/STATEMENT.md). A consists of (4,3,2),(8,3,2); B consists of (1,2,0),(1,3,0),(1,4,0),(1,5,0),(1,6,1),(2,1,0). At least one from each interval must occur. All remaining profiles are in A, B, or have rank greater than 17. Six designated blocks alone have d≤48 instead of 55. Select a least-ranked non-designated block, reverse the path if needed so no more than two blocks precede it, and apply the two-bit resource predicate with literal geometry unchanged.

The independent ordered census matches 30 eligible profiles and 109 oriented words. All 327 P0 alternate hypotheses have zero terminal counts, with exact independent oracle and uncapped fast replay agreement. The 117-word parent census identifies 13 previously open P0 alternate hypotheses with minimum nonspecial rank in B. The parent has 317 direct oracle vectors, independently replayed exactly, and these 13 separate certificate closures, giving 330/351 effective P0 coverage. Twenty-one P0 grouped hypotheses remain. No additional original U55 exclusions are claimed; the overall range remains 5,901–5,905.

```
python3 -B certificates/C1032-5901-u55-dual-ranks9-10-12-17-p0/verify.py
python3 -B certificates/C1032-5901-u55-dual-ranks9-10-12-17-p0/verify.py --existing-bank /path/to/bank55.tsv --oracle
```

The verifier pins or rebuilds the bank, checks the independent census and parent-rank coverage, and replays all 327 P0 hypotheses uncapped. The smoke mode audits coverage without repeating the path searches. This is not a kernel-checked Lean theorem.
