# C1034: Minimum profile ranks 9–10 at U55 are excluded for pattern P0

**Authors:** X Girls and Dot, 31 December 2026.

**Claim.** No candidate in the 5,901-play, weight-seven, five-long-join, S=0, U=55 open-path family with pattern P0 (four T3 and one T5) has minimum block-profile rank in [9,10]. This is a scoped exclusion, not an unrestricted lower bound.

Apply the grouped re-anchoring theorem of [C1019](../C1019-5901-u55-special-ranks12-15-p1/STATEMENT.md) with special profiles (4,3,2),(8,3,2). Six designated blocks alone cannot attain d=55 (d≤48). At least one designated block occurs; choose a minimum nonspecial block of rank >10 and reverse the path if necessary so at most two blocks precede it. The grouped ordered census gives 36 profiles and 117 oriented words, hence 351 P0 hypotheses.

The exact direct ledger consists of 317 earlier oracle rows independently replayed, plus eight reconstructed and independently replayed direct roots. The literal first-target geometry accounts for all 2,256 representative shards of the last eight roots, including three longer-budget retries. All exact direct vectors have zero terminal visits. The remaining 26 grouped alternate hypotheses are excluded by the pinned dual-interval dependencies [C1032](../C1032-5901-u55-dual-ranks9-10-12-17-p0/STATEMENT.md) and [C1033](../C1033-5901-u55-dual-ranks9-10-51-53-p0/STATEMENT.md), thirteen each. No direct vector is fabricated for a nested exclusion. The verifier checks both dependency manifests and every included file, independently reconciles the full grouped census, and maps each nested certificate to its precise nonspecial rank.

Of the 91 originally uncovered U55 hypotheses, exactly six have pattern P0 and minimum rank 9–10. These are now excluded, raising original U55 effective coverage to 1,061 of 1,146 (927 direct vectors and 134 distinct original certificate closures), leaving 85. The unrestricted range remains 5,901–5,905.

```
python3 -B certificates/C1034-5901-u55-special-ranks9-10-p0/verify.py
python3 -B certificates/C1034-5901-u55-special-ranks9-10-p0/verify.py --existing-bank /path/to/bank55.tsv --oracle
```

Default verification rebuilds or pins the bank, audits both ordered censuses, exact representative coverage and nested dependencies, and replays all 325 direct vectors plus the two nested certificates. Smoke audits coverage without full replay; oracle additionally checks the independent resource predicate. This is not kernel-checked Lean.
