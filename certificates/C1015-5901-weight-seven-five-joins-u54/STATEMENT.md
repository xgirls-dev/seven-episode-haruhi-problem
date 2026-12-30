# C1015: Five long joins at weight seven require deficit at least 55

**Authors:** X Girls and Dot, 30 December 2026.

**Claim.** A shortest seven-symbol superpermutation of length 5,901, total long-join weight seven, and five long joins cannot have deficit U=54. Together with [C1014](../C1014-5901-weight-seven-five-joins-u53/STATEMENT.md), this implies U≥55 in this family. This is a scoped computer-assisted exclusion, **not** a new unrestricted lower bound; the overall range remains 5,901–5,905.

## Reduction and exact coverage

The resource reduction gives E=14, Q=6 and C+q+7S=6, hence S=0. Repeat, extra-incidence and marked-cycle cases requiring S≥1 are impossible in this deficit. The six open-path blocks are repeat-free and class-disjoint. The five long joins have one of two patterns, four T3 and one T5 or three T3 and two T4. The target-directed bank has 2,116,749 words, with 8,907 ordered reversal-normalized roots per pattern, independently reconstructed by the pinned bank/census verifier. See the [complete continuation](../../continuation/w7d5-54-progress.md) for the reduction, proof decomposition and exact input hashes.

| Pattern | Complete roots | Depth 2 | Depth 3 | Depth 4 | Depth 5 | Complete paths |
|---|---:|---:|---:|---:|---:|---:|
| [4 T3 + T5](../../continuation/w7d5-54s0p0.tsv) | 8,907 | 472,062,408 | 1,906,216,809 | 316,494,246 | 949,001 | 0 |
| [3 T3 + 2 T4](../../continuation/w7d5-54s0p1.tsv) | 8,907 | 58,830,710 | 695,329,443 | 181,712,370 | 638,312 | 0 |

All 17,814 normalized root-pattern pairs are present, with zero terminal depth. Exact first-target partitions, equal normalized-mask relabelings, and half-open kept-bank offset intervals cover all choices without gaps or double-credit. There are 1,142 complete P0 and 724 complete P1 second-block interval partitions, and 272 complete third-stage singleton partitions. The P0 raw ledger contains 342,532 exact intervals; its compact ledger coalesces them into 1,142 intervals, independently verified to reproduce all complete representative vectors. The final P0 roots 7465 and 8703 have visit vectors (1,14,841,112,87,278,460,22,930,604,120,997,0) and (1,47,945,156,309,106,346,56,651,530,174,134,0), respectively.

The [verifier](verify.py) rebuilds the pinned bank/census unless an existing pinned bank is explicitly supplied, checks complete ordered root ledgers, reconstructs each raw block partition and exact derived shard, cross-checks the compact ledger and complete first-target partitions, and reconciles all third-stage rows. It optionally replays the full ordinary search or a specified root slice. Capped/interrupted searches contribute no credit.

## Reproduction

```sh
python3 -B certificates/C1015-5901-weight-seven-five-joins-u54/verify.py --smoke
python3 -B certificates/C1015-5901-weight-seven-five-joins-u54/verify.py --slice 0 0 12
# full ordinary exact replay (substantially longer)
python3 -B certificates/C1015-5901-weight-seven-five-joins-u54/verify.py
```

The final aggregate audit was independently rerun on the SHA-256-pinned existing U54 bank and census, the combined raw intervals, final root and shard ledgers and all third-stage singleton partitions. Every recorded terminal depth is zero; all gaps were exhausted. The audited full coverage is a union of completed direct replays and exact disjoint partitions, not a new single uncapped global replay. The result is not a kernel-checked Lean theorem.
