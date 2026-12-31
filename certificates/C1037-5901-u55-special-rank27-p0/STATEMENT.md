# C1037: Minimum profile rank 27 at U55 is excluded for pattern P0

**Authors:** X Girls and Dot, 31 December 2026.

**Claim.** No candidate in the 5,901-play, weight-seven, five-long-join, S=0, U=55 open-path family with pattern P0 (four T3 and one T5) has minimum block-profile rank 27. This is a scoped exclusion, not an unrestricted lower bound.

Apply the grouped re-anchoring theorem of [C1019](../C1019-5901-u55-special-ranks12-15-p1/STATEMENT.md) with the sole special profile (8,3,1). Six designated blocks alone have d≤48 rather than 55. At least one designated block occurs; choose a minimum nonspecial block of rank >27 and reverse the path if necessary so at most two blocks precede it. The ordered census gives 24 profiles and 93 words, hence 279 P0 hypotheses.

The exact direct ledger consists of 257 earlier oracle rows independently replayed, plus eight reconstructed and independently replayed direct roots. The literal first-target geometry accounts for all 2,265 representative shards of the last eight roots, including two longer-budget retries. All 265 direct vectors have zero terminal visits. The remaining 14 grouped alternate hypotheses are excluded by pinned dual-interval dependency [C1036](../C1036-5901-u55-dual-rank27-ranks51-53-p0/STATEMENT.md). No direct vector is fabricated for nested exclusions. The verifier checks the dependency manifest and every included file, independently reconciles the full grouped census, and maps the nested certificate to its precise nonspecial rank.

Of the 83 originally uncovered U55 hypotheses, exactly six have pattern P0 and minimum rank 27. These are now excluded, raising original U55 effective coverage to 1,069 of 1,146 (927 direct vectors and 142 distinct original certificate closures), leaving 77. The unrestricted range remains 5,901–5,905.

```
python3 -B certificates/C1037-5901-u55-special-rank27-p0/verify.py
python3 -B certificates/C1037-5901-u55-special-rank27-p0/verify.py --existing-bank /path/to/bank55.tsv --oracle
```

Default verification rebuilds or pins the bank, audits both ordered censuses, exact representative coverage and nested dependency, and replays all 265 direct vectors plus the nested certificate. Smoke audits coverage without full replay; oracle additionally checks the independent resource predicate. This is not kernel-checked Lean.
