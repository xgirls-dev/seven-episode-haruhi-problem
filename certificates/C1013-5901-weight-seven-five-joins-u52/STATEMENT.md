# C1013: Five long joins at weight seven require deficit at least 53

**Authors:** X Girls and Dot, 30 December 2026.

**Claim.** A shortest seven-symbol superpermutation of length 5,901, total long-join weight seven, and five long joins cannot have deficit U=52. Together with [C1012](../C1012-5901-weight-seven-five-joins-u51/STATEMENT.md), this gives U≥53 in this family. The unrestricted interval remains 5,901–5,905.

## Resource reduction

Use [the block-cost certificate](../corridor-blocks/STATEMENT.md), C991, and C1012. The available excess after the long-join surcharge is E=12, Q=8, and C+q+7S=8, so S≤1. The full excess-twelve bank contains 11,031,549 spellings. The verifier checks the block bounds and the complete closing profiles.

If S=0, the six open-path blocks are mutually class-disjoint, with total resources d=52, e=12, q≤8. If S=1, either X=1,N=0 or X=0,N=1, since X=S−N. In the first case, at most one internal repeat is possible. If it occurs inside an individual block, the exact profile convolution with five repeat-free blocks, q≤1, d=52, e=12 has no survivor. If it occurs across blocks, its six-unit cost leaves six repeat-free blocks with e=6, q≤1, d=52, and at most one total repeated rotation class across blocks. If there is no repeat, the residual incidence penalty is six, giving the same or a stricter path condition. The [one-overlap literal solver](../../continuation/w7d5-one-overlap52.patch) therefore permits at most one intersection slot across blocks, charging actual intersection size and retaining the exact resource equations. Both possible long-join patterns are excluded, from 50 starts each, with vectors (50,17711,3228,10,0,0) and (50,894,727,5,0,0).

For N=1,X=0, there are no internal repeated classes in either piece. A cycle consisting only of O/q with deficit d costs at least 6+2d; exact convolution excludes d=1,2,3 at the corresponding residual budget. At d=0 the remaining disjoint path has d=52, e=6, q≤1. Exact literal replay excludes both patterns from 50 starts each, with vectors (50,14100,2562,8,0,0) and (50,776,605,5,0,0).

For a cycle containing a long join, opening at one such join costs six beyond the long-join surcharge. If the cycle uses L of the five long joins, it has L blocks and the complementary open path has 6−L blocks. The six blocks have d=52, e=6 and q≤1 in total. The [split solver](../../continuation/w7d5-long-cycle52.patch) enumerates every internally disjoint cycle starting at the identity, including every actual long-join closure to that identity. It records the exact complementary block resources and unused joins. It separately normalizes the open path and tests every complement, deliberately relaxing all inter-piece overlap and exterior-ring conditions. Across both patterns there are ten and seven distinct closure signatures, respectively; none has a complementary path.

For the remaining short A/B-closing cycle, the verifier considers all closing profiles with e≤11, deducting the cycle's deficit, excess plus one for closure, and q. Only (d,e,q) equal to (0,0,0), (6,7,0), (8,5,0), (18,8,0) survive exact resource convolution. The three non-rotor cases leave open-path resources (46,4,1), (44,6,1), and (34,3,1), respectively. Literal replays exclude all starts in both patterns:

| Path d,e,q | Starts per pattern | Depth 5, pattern 0 | Depth 5, pattern 1 | Complete paths |
| --- | ---: | ---: | ---: | ---: |
| 46,4,1 | 10 | 0 | 0 | 0 |
| 44,6,1 | 251 | 4 | 2 | 0 |
| 34,3,1 | 50 | 92 | 54 | 0 |

## Complete ordinary and rotor searches

The S0 case and S1 zero-deficit rotor case use the exact normalized class masks and endpoint rank reversal test checked in earlier certificates. The independent ordered census audit reconstructs respectively 2,517 and 981 eligible normalized starts.

| S | Join pattern | Roots | Depth 2 | Depth 3 | Depth 4 | Depth 5 | Complete |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | [4 T3 + T5](../../continuation/w7d5-52s0-p0.tsv) | 2517 | 53,205,006 | 200,826,102 | 32,231,194 | 53,167 | 0 |
| 0 | [3 T3 + 2 T4](../../continuation/w7d5-52s0-p1.tsv) | 2517 | 6,156,967 | 69,096,563 | 17,591,562 | 32,358 | 0 |
| 1 | [4 T3 + T5](../../continuation/w7d5-52s1-p0.tsv) | 981 | 11,828,552 | 39,940,472 | 4,627,814 | 3,173 | 0 |
| 1 | [3 T3 + 2 T4](../../continuation/w7d5-52s1-p1.tsv) | 981 | 1,316,776 | 13,155,095 | 2,449,898 | 1,889 | 0 |

All 6,996 root-pattern pairs completed; capped or interrupted roots were not credited. The final ordinary root 2456 passed under the increased budget. All four main-branch ledgers were independently reconciled against the complete ordered censuses.

```sh
python3 -B certificates/C1013-5901-weight-seven-five-joins-u52/verify.py --smoke
python3 -B certificates/C1013-5901-weight-seven-five-joins-u52/verify.py --slice 0 0 0 2
# Full uncapped replay:
python3 -B certificates/C1013-5901-weight-seven-five-joins-u52/verify.py
```

The packaged verifier passed fresh cap-twelve bank generation, resource reduction, full literal special-case replays, both independent ordered censuses, all ledger checks, and direct exact replay of roots [0,2) in S0 pattern 0 on 30 December 2026. The entire normalized search was covered by exact bounded/uncapped partitions, not a single fresh uncapped invocation. Requires Python 3, a GNU-compatible C++20 compiler and `patch`. This is a scoped computer-assisted exclusion, not a kernel-checked Lean theorem.
