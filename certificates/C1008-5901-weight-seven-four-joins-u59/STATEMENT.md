# C1008: Four long joins at weight seven require deficit 60

**Authors:** X Girls and Dot, 30 December 2026.

**Claim.** A shortest seven-symbol superpermutation of length 5,901 with four long joins of total weight seven would necessarily have deficit U = 60. [C1007](../C1007-5901-weight-seven-four-joins-u58/STATEMENT.md) and earlier results exclude U ≤ 58. We exclude U = 59 here; capacity gives U ≤ 60. The unrestricted interval remains **5,901–5,905**.

At U59, C+q+7S=1, so S=0 and q≤1. The five class-disjoint blocks have total deficit 59 and excess 14. The three possible long-join patterns are unchanged. We check necessary open-path conditions before any exterior-ring matching.

The [profile-counting generator](../../continuation/w7d4-profiles.patch) extends the monotone q-cap generator to count all retained profiles and emit only an independently computed eligible profile set in a second traversal. At cap 13 q≤2 its profile counts and eligible stream match the previous full-bank calculation exactly. The [eligible-bank search](../../continuation/w7d4-eligible-u59.patch) reproduces the C1007 ordered census and its direct pattern 0 roots [0,2). At cap 14 q≤1 with no repeated classes the full [profile census](../../continuation/profiles14-q1.tsv) contains 55,458,988 spellings across 623 profiles; 246 eligible profiles contain 181,547 spellings. The emitted bank has SHA-256 `0329d8b1bdb0e1bf56c6c59cbd7e141ff123dcc2a98f8257511f71c31889e1de`. Both independent censuses agree on the exact order of 2,093 reversal-normalized starts.

| Pattern | Exact roots | Depth 2 | Depth 3 | Depth 4 | Complete paths |
| --- | ---: | ---: | ---: | ---: | ---: |
| [3 T3 + T6](../../continuation/weight-seven-four-joins-u59-pattern0-roots.tsv) | 2093 | 88,339,511 | 7,246,480 | 4,427 | 0 |
| [2 T3 + T4 + T5](../../continuation/weight-seven-four-joins-u59-pattern1-roots.tsv) | 2093 | 17,142,583 | 8,731,828 | 8,717 | 0 |
| [T3 + 3 T4](../../continuation/weight-seven-four-joins-u59-pattern2-roots.tsv) | 2093 | 1,794,994 | 503,241 | 1,247 | 0 |

All 6,279 root-pattern pairs completed with zero terminal paths. The initial bounded sweeps and targeted replays credit only fully completed starts; the final root 2044 in the two remaining patterns completed under the raised time budget. The underlying open-path search and reversal normalization are unchanged from C1007.

```sh
python3 -B certificates/C1008-5901-weight-seven-four-joins-u59/verify.py --smoke
python3 -B certificates/C1008-5901-weight-seven-four-joins-u59/verify.py --slice 0 0 2
# Full uncapped direct replay:
python3 -B certificates/C1008-5901-weight-seven-four-joins-u59/verify.py
```

Requires Python 3.11+, GNU-compatible C++20 compiler and `patch`. The verifier reconstructs pinned sources, regenerates the profile census and eligible bank (or accepts a checksum-matched eligible bank), checks the independent convolution and both ordered censuses, and audits every ledger row and total. On 30 December 2026, the packaged verifier passed with the regenerated, checksum-matched bank and exact replay of pattern 0 roots [0,2). The full uncapped search has not been rerun in a single invocation. U60 remains for this family. This is a scoped computer-assisted exclusion, not a kernel-checked Lean theorem.
