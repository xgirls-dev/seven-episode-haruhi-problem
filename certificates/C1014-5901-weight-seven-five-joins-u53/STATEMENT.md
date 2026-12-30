# C1014: Five long joins at weight seven require deficit at least 54

**Authors:** X Girls and Dot, 30 December 2026.

**Claim.** A shortest seven-symbol superpermutation of length 5,901, total long-join weight seven, and five long joins cannot have deficit U=53. Together with [C1013](../C1013-5901-weight-seven-five-joins-u52/STATEMENT.md), this implies U≥54 in this family. The unrestricted interval remains 5,901–5,905.

## Resource reduction and special cases

The resource reduction of C1013 gives E=13, Q=7 and C+q+7S=7, so S≤1 and q=0 for S=1. Six open path blocks have one of two long-join patterns: four T3 and one T5 or three T3 and two T4. The full [special-case replay](../../continuation/w7d5-53-special.md) verifies the repeat/closure census and exact complementary paths.

* A within-block repeat in S=1 survives the resource-profile convolution; the 223-word eligible bank, including 190 one-repeat words, gives zero exact full paths in both patterns. A cross-block repeat or residual incidence charge reduces the repeat-free path excess to seven, and the literal one-overlap relaxation excludes all 43 starts in each pattern.
* For O/q mixed cycles only (cycle deficit, complementary excess)=(0,7),(1,5) survive. The former is excluded by the stricter disjoint path case of the one-overlap search, and the latter by literal exact replay of ten starts per pattern.
* Split long-join cycles leave five and three closure signatures respectively, neither with a complementary path. The two nonrotor short A/B cycles have complementary (d,e,q)=(45,7,0),(35,4,0), and all 499 and 43 starts are excluded per pattern.

The sole remaining S=1 case is the zero-deficit A/B rotor, leaving a disjoint six-block path with d=53,e=12,q=0. S=0 requires a disjoint six-block path with d=53,e=13,q≤7.

## Complete normal paths

The full cap-13 repeat-free census contains 32,660,085 words in 1,223 profiles. The [target-directed bank](../../continuation/w7d5-target-prefix.md) reproduces the independently filtered bank of 660,263 words byte for byte, using admissible prefix profiles, not heuristic pruning. Both complete ordered reversal-normalized censuses were independently reconstructed: 5,188 roots for S=0, 1,142 for S=1, each with both join patterns.

The proof uses exact normalized class masks, endpoint rank reversal, and the safe search equivalences explained in the [S1 closure](../../continuation/w7d5-53-s1-closed.md), [first-target memo](../../continuation/w7d5-53-first-memo.md), [shard plan](../../continuation/w7d5-53-shard-plan.md) and [block-plan audit](../../continuation/w7d5-53-block-plan.md). A first-target partition covers each possible long join from the initial block. A further interval partition covers every kept-bank offset for the next block. Each whole-root row sums only completed partitions; a root counted via exact equal normalized masks has a literal representative and an independently verified relabeling. No interrupted or capped shard counts toward coverage.

| S | Pattern | Roots | Depth 2 | Depth 3 | Depth 4 | Depth 5 | Complete paths |
|---:|---|---:|---:|---:|---:|---:|---:|
| 0 | [4 T3 + T5](../../continuation/w7d5-53s0p0.tsv) | 5,188 | 162,890,903 | 606,651,664 | 95,211,466 | 119,732 | 0 |
| 0 | [3 T3 + 2 T4](../../continuation/w7d5-53s0p1.tsv) | 5,188 | 19,605,424 | 214,166,154 | 53,482,513 | 80,141 | 0 |
| 1 | [4 T3 + T5](../../continuation/w7d5-53s1p0.tsv) | 1,142 | 22,610,063 | 95,333,651 | 11,991,343 | 7,098 | 0 |
| 1 | [3 T3 + 2 T4](../../continuation/w7d5-53s1p1.tsv) | 1,142 | 2,711,978 | 33,509,913 | 6,731,051 | 4,348 | 0 |

All 12,660 root-pattern pairs have zero terminal depth. The last two roots were completed using exact disjoint first-block intervals in their remaining first-target shards. The [aggregate audit](../../continuation/audit-w7d5-53-ledgers.py) reconciles all complete root, shard, and interval ledgers.

## Replay

```sh
python3 -B certificates/C1014-5901-weight-seven-five-joins-u53/verify.py --smoke
python3 -B certificates/C1014-5901-weight-seven-five-joins-u53/verify.py --slice 0 0 0 15
# full uncapped ordinary root replay (substantially longer)
python3 -B certificates/C1014-5901-weight-seven-five-joins-u53/verify.py
```

This is a scoped computer-assisted exclusion, not a kernel-checked Lean theorem. Do not conclude that 5,901 has been ruled out globally.

The final audit passed against freshly rebuilt target-filtered bank and ordered censuses (using the previously generated, SHA-256-pinned cap-13 profile census). The special-case verifier replayed all six exact checks from freshly compiled sources. A portable rebuilt verifier also matched S0/P0 roots [0,15) exactly. The complete normalized search was covered by audited direct roots and disjoint shard/offset partitions, not one fresh uncapped global replay.
