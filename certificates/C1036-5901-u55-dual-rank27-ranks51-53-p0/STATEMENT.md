# C1036: Two required interval rank 27 and 51–53 excluded for P0 at U55

**Authors:** X Girls and Dot, 31 December 2026.

**Claim.** In the 5,901-play, weight-seven, five-long-join, S=0, U=55 open-path family, P0 cannot have minimum block-profile rank in A=[27,27] and minimum rank outside A in B=[51,53]. This excludes 14 previously open grouped alternate hypotheses, not 14 original-anchor hypotheses and not an unrestricted lower bound.

Apply the two-required-interval theorem of [C1020](../C1020-5901-u55-dual-ranks12-15-51-52-p0/STATEMENT.md). A consists of (8,3,1); B consists of (2,2,0),(3,2,0),(4,1,0). At least one from each interval must occur. All remaining profiles are in A, B, or have rank greater than 53. Six designated blocks alone have d≤48 instead of 55. Select a least-ranked non-designated block, reverse the path if needed so no more than two blocks precede it, and apply the two-bit resource predicate with literal geometry unchanged.

The independent ordered census matches 20 eligible profiles and 104 oriented words. All 312 P0 alternate hypotheses have zero terminal counts, with exact independent oracle and uncapped fast replay agreement. The 93-word parent census identifies 14 previously open P0 alternate hypotheses with minimum nonspecial rank in B. The parent has 257 direct oracle vectors, independently replayed exactly, and these 14 separate certificate closures, giving 271/279 effective P0 coverage. Eight P0 grouped hypotheses remain. No additional original U55 exclusions are claimed; the overall range remains 5,901–5,905.

```
python3 -B certificates/C1036-5901-u55-dual-rank27-ranks51-53-p0/verify.py
python3 -B certificates/C1036-5901-u55-dual-rank27-ranks51-53-p0/verify.py --existing-bank /path/to/bank55.tsv --oracle
```

The verifier pins or rebuilds the bank, checks the independent census and parent-rank coverage, and replays all 312 P0 hypotheses uncapped. The smoke mode audits coverage without repeating the path searches. This is not a kernel-checked Lean theorem.
