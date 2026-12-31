# C1018: The rank-four minimum-profile branch at deficit 55 is excluded

**Authors:** X Girls and Dot, 31 December 2026.

**Claim.** There is no candidate in the 5,901-play, weight-seven, five-long-join, S=0, U=55 open-path family whose least-ranked block profile in the pinned U55 bank is (d,e,q)=(0, 3, 0), rank 4. All 6 previously unresolved original hypotheses having root 17 (kept-bank offset 704114) are therefore excluded. This is a scoped computer-assisted exclusion, not a new unrestricted lower bound. The overall range remains 5,901–5,905.

The [special-profile re-anchoring theorem and checker from C1016](../C1016-5901-u55-special-rank6/STATEMENT.md) apply with exact special profile (0, 3, 0), requiring at least one such block and allowing other profiles only at or above the chosen minimum non-special anchor rank. Not all six blocks can be special because 6*0 is not 55. The resource predicate subtracts the exact resources of z special blocks before checking the threshold for n-z non-special blocks. All geometric and orientation constraints are unchanged. The independent literal census audit gives 79 oriented words and 474 pattern/position/word hypotheses; it checks reversal closure. This covers the union of the six original hypotheses for the indicated root, not their individual visit vectors.

All 474 alternate hypotheses completed with zero terminal paths in the independent resource-oracle search and a separately compiled fast replay, with identical full depth vectors. Each pattern and position has 79 exact entries. The original direct ledger of 927 rows is preserved; with the distinct certificate closures already recorded and these 6 additional closures, 941 of 1,146 original hypotheses are covered and 205 remain. The separate alternate zero-profile branch remains open.

## Reproduction

The verifier uses the SHA-256-pinned checker, oracle patch and independent audit scripts from C1016, with the rank-four census and exact ledger included here. It defaults to rebuilding the U55 bank, independently auditing the ordered census, and running the complete uncapped search.

```sh
python3 -B certificates/C1018-5901-u55-special-rank4/verify.py
python3 -B certificates/C1018-5901-u55-special-rank4/verify.py --existing-bank /path/to/bank55.tsv --oracle
```

This is not a kernel-checked Lean theorem. The included SHA256SUMS covers the certificate files; the verifier also pins all reused checker and audit sources.
