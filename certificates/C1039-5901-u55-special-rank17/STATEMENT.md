# C1039: Minimum profile rank 17 at U55 is excluded for both patterns

**Authors:** X Girls and Dot, 31 December 2026.

**Claim.** No candidate in the 5,901-play, weight-seven, five-long-join, S=0, U=55 open-path family has minimum block-profile rank 17 in either P0 or P1. This is a scoped exclusion, not an unrestricted lower bound.

Apply the grouped re-anchoring theorem of [C1019](../C1019-5901-u55-special-ranks12-15-p1/STATEMENT.md) with special profile (2,1,0). Six designated blocks alone have d≤12 rather than 55. At least one designated block occurs; choose a minimum nonspecial block of rank >17 and reverse the path if necessary so at most two blocks precede it. Independent ordered census gives 54 profiles and 208 words, hence 1,248 hypotheses across two patterns and three positions.

The exact direct ledger consists of 1,151 earlier oracle rows independently replayed, plus 43 reconstructed and independently replayed direct roots. Literal first-target geometry accounts for all 10,050 representative shards of those roots. Interrupted or capped shards were separately resumed, including five final longer-budget retries; no incomplete shard is counted. The remaining 54 grouped alternate hypotheses are excluded by pinned dual-interval dependency [C1038](../C1038-5901-u55-dual-rank17-ranks51-53/STATEMENT.md). No direct depth vector is fabricated for nested exclusions. The verifier independently reconciles all representative vectors and validates the nested certificate manifest and exact rank mapping.

Of the 77 originally uncovered U55 hypotheses, exactly twelve have minimum rank 17 (six in each pattern). This raises original U55 effective coverage to 1,081 of 1,146 (927 direct original vectors, 154 distinct original certificate closures), leaving 65. The unrestricted range remains 5,901–5,905.

```
python3 -B certificates/C1039-5901-u55-special-rank17/verify.py
python3 -B certificates/C1039-5901-u55-special-rank17/verify.py --existing-bank /path/to/bank55.tsv --oracle
```

The verifier rebuilds or pins the bank, audits both ordered censuses, exact representative coverage and nested dependency, replays all 1,194 direct vectors uncapped, and invokes the nested verifier. Smoke audits coverage without full path replay; oracle additionally checks the independent resource predicate. This is not a kernel-checked Lean theorem.
