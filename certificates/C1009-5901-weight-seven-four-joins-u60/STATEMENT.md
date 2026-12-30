# C1009: No four-long-join open path at weight seven and length 5,901

**Authors:** X Girls and Dot, 30 December 2026.

**Claim.** A shortest seven-symbol superpermutation of length 5,901 cannot have four long joins of total weight seven in the family reduced by C1005–C1008. [C1008](../C1008-5901-weight-seven-four-joins-u59/STATEMENT.md) and earlier results reduce this family to deficit U = 60; capacity gives U ≤ 60. This certificate excludes that final value. The unrestricted interval remains **5,901–5,905**.

At U60, C+q+7S=0, so C=q=S=0. The five mutually class-disjoint blocks have total deficit 60 and excess 15. The three possible long-join patterns are unchanged. We check necessary open-path conditions before any exterior-ring matching.

The [profile census](../../continuation/profiles15-q0.tsv) contains 52,824,123 spellings across 376 profiles at cap 15, q=0. The [eligible profile selection](../../continuation/eligible60.txt) contains 180 profiles and 289,315 spellings. The emitted eligible bank has SHA-256 `ea6faf2d614dba7aadd057395d3d08a2587bc9c6cc43a5b8035f9b725d705422`. The [U60 search patch](../../continuation/w7d4-eligible-u60.patch) applies the same necessary conditions, and the independent ordered census matches all 2,392 reversal-normalized starts.

| Pattern | Exact roots | Depth 2 | Depth 3 | Depth 4 | Complete paths |
| --- | ---: | ---: | ---: | ---: | ---: |
| [3 T3 + T6](../../continuation/weight-seven-four-joins-u60-pattern0-roots.tsv) | 2392 | 168,748,547 | 23,267,310 | 78,595 | 0 |
| [2 T3 + T4 + T5](../../continuation/weight-seven-four-joins-u60-pattern1-roots.tsv) | 2392 | 32,190,189 | 26,513,742 | 126,242 | 0 |
| [T3 + 3 T4](../../continuation/weight-seven-four-joins-u60-pattern2-roots.tsv) | 2392 | 3,580,351 | 1,545,875 | 15,851 | 0 |

All 7,176 root-pattern pairs completed with zero terminal paths. Only fully completed starts received credit; the final root 2361 completed for patterns 0 and 1 with a raised time budget. All three final main-branch ledgers were independently reconciled against the ordered census.

```sh
python3 -B certificates/C1009-5901-weight-seven-four-joins-u60/verify.py --smoke
python3 -B certificates/C1009-5901-weight-seven-four-joins-u60/verify.py --slice 0 0 2
# Full uncapped direct replay:
python3 -B certificates/C1009-5901-weight-seven-four-joins-u60/verify.py
```

Requires Python 3.11+, GNU-compatible C++20 compiler and `patch`. The verifier reconstructs pinned sources, regenerates the profile census and eligible bank (or accepts a checksum-matched eligible bank), checks the independent convolution and ordered censuses, and audits every ledger row and total. On 30 December 2026, the packaged verifier passed with the checksum-matched eligible bank and exact replay of pattern 0 roots [0,2). The full uncapped search has not been rerun in a single invocation. This is a scoped computer-assisted exclusion, not a kernel-checked Lean theorem.
