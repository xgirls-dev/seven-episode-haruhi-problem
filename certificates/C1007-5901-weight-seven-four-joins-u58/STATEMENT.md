# C1007: Four long joins at weight seven require deficit at least 59

**Authors:** X Girls and Dot, 30 December 2026.

**Claim.** At 5,901 plays, a shortest seven-symbol superpermutation with four long joins of total weight seven needs deficit U ≥ 59. [C1006](../C1006-5901-weight-seven-four-joins-u57/STATEMENT.md) and earlier certificates exclude U ≤ 57. We exclude U = 58 here. The unrestricted interval remains **5,901–5,905**.

At W = 7 and U = 58, the capacity identity gives C + q + 7S = 2, forcing S = 0 and q ≤ 2. Four long joins separate five class-disjoint blocks of deficit 58 and excess 13. The three possible patterns are (T3,T4,T5,T6) = (3,0,0,1), (2,1,1,0), and (1,3,0,0). The search tests necessary path conditions, not exterior-ring completion.

The [q-cap generator](../../continuation/w7d4-qcap.patch) rejects excess q seams and non-q repeated classes as monotone inadmissibilities. On the cap-12 control its bank matches the filtered original bank byte for byte. The restricted cap-13 bank has 28,957,416 spellings and SHA-256 `d3b3ebf968015f0298707deef15ae2d07d57cee823f380ad9e6e0585e0c8a91c`. The [streaming solver](../../continuation/w7d4-stream-u58.patch) applies the same exact two-pass resource test and normalized mask checks as C1006; all U57 visit counts match C1006. C++ and independent Python agree on 255 eligible profiles and 72,773 spellings.

The [orientation patch](../../continuation/w7d4-orient-u58.patch) verifies reversal of every state/class, short move and T3–T6 bridge. Rank profiles by eligible spelling counts and then resource tuple. At least one of a path and its reverse has first rank at most final rank, including ties. The final-rank recurrence only rejects roots or prefixes that cannot reach a sufficient final rank on the remaining resource budget. The independent endpoint-and-three-interior-profile census exactly matches the C++ ordered list of 1,327 normalized roots.

| Pattern | Exact roots | Depth 2 | Depth 3 | Depth 4 | Terminal paths |
| --- | ---: | ---: | ---: | ---: | ---: |
| [3 T3 + T6](../../continuation/weight-seven-four-joins-u58-pattern0-roots.tsv) | 1327 | 33,350,552 | 2,719,374 | 3,037 | 0 |
| [2 T3 + T4 + T5](../../continuation/weight-seven-four-joins-u58-pattern1-roots.tsv) | 1327 | 6,501,013 | 3,475,247 | 5,463 | 0 |
| [T3 + 3 T4](../../continuation/weight-seven-four-joins-u58-pattern2-roots.tsv) | 1327 | 658,383 | 194,191 | 619 | 0 |

All 3,981 root-pattern pairs are accounted for with zero terminals. The [targeted root selector](../../continuation/w7d4-list-u58.patch) replays selected roots in increasing order and the independent auditor credits only complete roots; both literal control roots 0 and 2 matched earlier exact vectors. Capped or interrupted roots have no credit. The [continuation](../../continuation/weight-seven-four-joins-u58.md) records the exact partitions.

```sh
python3 -B certificates/C1007-5901-weight-seven-four-joins-u58/verify.py --smoke
python3 -B certificates/C1007-5901-weight-seven-four-joins-u58/verify.py --slice 0 0 2
# Full uncapped direct replay:
python3 -B certificates/C1007-5901-weight-seven-four-joins-u58/verify.py
```

Requires Python 3.11+, GNU-compatible C++20 compiler and `patch`. The verifier pins sources and ledgers, regenerates the restricted bank (or accepts an exact checksum-matched bank), compares independent ordered censuses, and checks all ledger rows and depth totals. On 30 December 2026 the packaged verifier passed using the checksum-matched regenerated bank and independently replayed pattern 0 roots [0,2). Full uncapped replay in one invocation has not been run. U = 59–60 remain in this family. This is a scoped computer-assisted exclusion, not a Lean theorem.
