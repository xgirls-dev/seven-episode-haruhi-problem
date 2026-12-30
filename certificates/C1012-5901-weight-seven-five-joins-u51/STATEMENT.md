# C1012: Five long joins at weight seven require deficit at least 52

**Authors:** X Girls and Dot, 30 December 2026.

**Claim.** At length 5,901, a shortest seven-symbol superpermutation of total long-join weight seven and five long joins cannot have deficit U=51. Combined with [C1011](../C1011-5901-weight-seven-five-joins-u46-u50/STATEMENT.md), this family requires U≥52. The unrestricted interval remains 5,901–5,905.

## Incidence reduction

Use the accounting of [the block-cost certificate](../corridor-blocks/STATEMENT.md) and C1011. E=11, Q=9 and C+q+7S=9, hence S≤1. The exhaustive cap-eleven bank contains 3,641,065 spellings; every block satisfies d≤4+6e. Repetitions occur only at e≥8, with maximum repeating-block deficit respectively 9,15,19,21 at e=8,9,10,11.

A repeating path block can occur at most once (E=11). It leaves at most three excess units; any short A/B cycle must therefore be a zero-deficit rotor. A long-join or O/q-only cycle would consume at least six and cannot coexist with this repeat. The deficit is bounded by d_max(e)+20+6(11−e)<51 in all four repeating rows. No short-closing block through e=10 contains repetitions, as checked by the complete census. Thus there are no within-block repeats.

If the path repeats across long cuts, it consumes six excess and an incidence unit; or if the residual incidence rank is positive, it also consumes six excess and S≥1. In both cases S=1, so the six path blocks have combined deficit 51, excess at most five, q≤2 and no within-block repeats. No additional nonordinary cycle can coexist with positive rank because S=N+X≤1. Exact profile convolution excludes every such row. A nonordinary cycle with a long join costs at least six beyond the surcharge; opening it at that join gives six blocks across it and the path, with the same relaxed resource bound. An O/q-only cycle of deficit d costs at least 6+2d; it leaves six blocks of deficit 51−d, excess at most 5−2d and q≤2. The verifier checks all d=0,1,2 and all such integral excess values; none survives.

It follows that X=0 and S=N, no across-block repeats occur, and the six path blocks are class-disjoint. If S=1, only a short A/B-closing cycle can remain. The verifier independently checks every short-closing bank profile with e≤10 and subtracts its deficit, excess plus one, and q. Only the zero-deficit rotor and (d,e,q)=(8,5,0) survive resource convolution. Thus we need exactly three open-path resource tuples:

| S | Cycle deficit | Path d | Path e | Path q cap |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 51 | 11 | 9 |
| 1 | 0 | 51 | 10 | 2 |
| 1 | 8 | 43 | 5 | 2 |

The last tuple is eliminated by the literal engine: both patterns start from 13 eligible blocks, with visit vectors (13,1637,393,2,0,0) and (13,113,266,6,0,0).

## Complete normalized search

The two remaining tuples use the normalized class masks and endpoint rank reversal test already checked in C1011. The independent convolution and ordered census audit reconstructs all 1,380 and 559 normalized roots, respectively.

| S | Join pattern | Roots | Depth 2 | Depth 3 | Depth 4 | Depth 5 | Complete |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | [4 T3 + T5](../../continuation/w7d5-51s0-p0.tsv) | 1380 | 16,537,141 | 56,264,274 | 7,663,703 | 3,795 | 0 |
| 0 | [3 T3 + 2 T4](../../continuation/w7d5-51s0-p1.tsv) | 1380 | 1,843,024 | 18,480,837 | 4,156,325 | 1,950 | 0 |
| 1 | [4 T3 + T5](../../continuation/w7d5-51s1-p0.tsv) | 559 | 3,817,760 | 10,388,325 | 840,240 | 203 | 0 |
| 1 | [3 T3 + 2 T4](../../continuation/w7d5-51s1-p1.tsv) | 559 | 399,130 | 3,273,827 | 450,513 | 41 | 0 |

All 3,878 normalized root-pattern pairs completed exactly; interrupted and capped runs received no credit. The final S0 roots 1247 and 1349 completed with raised caps. The published ledgers were independently fetched and reconciled against both ordered censuses.

```sh
python3 -B certificates/C1012-5901-weight-seven-five-joins-u51/verify.py --smoke
python3 -B certificates/C1012-5901-weight-seven-five-joins-u51/verify.py --slice 0 0 0 2
# Full uncapped exact replay:
python3 -B certificates/C1012-5901-weight-seven-five-joins-u51/verify.py
```

The packaged verifier passed the fresh bank generation, complete resource reduction, literal-cycle replay, both ordered census audits, all ledger checks, and exact replay of the first two S0 pattern-0 roots on 30 December 2026. A single fresh uncapped replay of the entire ledger was not attempted. Requires Python 3, a GNU-compatible C++20 compiler and `patch`. This is a scoped computer-assisted exclusion, not a kernel-checked Lean theorem.
