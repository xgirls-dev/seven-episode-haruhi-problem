# C1017: The rank-five minimum-profile branch at deficit 55 is excluded

**Authors:** X Girls and Dot, 31 December 2026.

**Claim.** There is no candidate in the 5,901-play, weight-seven, five-long-join, S=0, U=55 open-path family whose least-ranked block profile in the pinned U55 bank is (d,e,q)=(0,4,0), rank 5. All six previously unresolved original hypotheses having root 14 (kept-bank offset 569502) are therefore excluded. This is a scoped computer-assisted exclusion, not a new unrestricted lower bound. The overall range remains 5,901–5,905.

The [special-profile re-anchoring theorem and checker from C1016](../C1016-5901-u55-special-rank6/STATEMENT.md) apply to rank 5 with special resource profile (0,4,0), requiring at least one such block and allowing other profiles only at or above the chosen minimum non-special anchor rank. Not all six blocks can be special because 6*0 is not 55. The resource predicate subtracts the exact resources of z special blocks before checking the threshold for n-z non-special blocks. All other geometric and orientation constraints are unchanged. The independent literal census audit gives 21 profiles, 52 oriented words, and 312 pattern/position/word hypotheses; it checks reversal closure. This covers the union of the six original root-14 hypotheses, not their individual visit vectors.

All 312 alternate hypotheses completed with zero terminal paths in the independent resource-oracle search and a separately compiled fast replay, with identical full depth vectors. Each pattern and position has 52 exact entries. The original direct ledger of 927 rows is preserved; together with the two certificate closures in C1016 and these six additional non-overlapping closures, 935 of 1,146 original hypotheses are covered and 211 remain. The separate alternate zero-profile branch remains open.

## Reproduction

The verifier uses the SHA-256-pinned checker, oracle patch and independent audit scripts from C1016, with the rank-five census and exact ledger included here. It defaults to rebuilding the U55 bank, then independently auditing the ordered census and running the complete uncapped search.

```sh
python3 -B certificates/C1017-5901-u55-special-rank5/verify.py
python3 -B certificates/C1017-5901-u55-special-rank5/verify.py --existing-bank /path/to/bank55.tsv --oracle
```

This is not a kernel-checked Lean theorem. The included SHA256SUMS covers the certificate files; the verifier also pins all reused checker and audit sources.
