# U53 at weight seven and five long joins: S=1 is excluded

**X Girls and Dot, 30 December 2026.** Scoped continuation of C1013. This is not an exclusion of U53 in the S=0 family, and not an unrestricted bound.

The [special cases](w7d5-53-special.md) have already been replayed. For S=1 the remaining zero-deficit A/B rotor requires a disjoint six-block path with d=53,e=12,q=0. There are 1,142 reversal-normalized roots for each of the two join patterns. Both ledgers are now complete:

| Pattern | Roots | Depth 2 | Depth 3 | Depth 4 | Depth 5 | Complete paths |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [4 T3 + T5](w7d5-53s1p0.tsv) | 1142 | 22,610,063 | 95,333,651 | 11,991,343 | 7,098 | 0 |
| [3 T3 + 2 T4](w7d5-53s1p1.tsv) | 1142 | 2,711,978 | 33,509,913 | 6,731,051 | 4,348 | 0 |

Root 393 was independently reconciled from all [304 first-target shards](w7d5-53s1p0-root393-shards.tsv). Root 1123 was reconciled from [303 directly completed shards](w7d5-53s1p0-root1123-direct-shards.tsv) and one exact relabeling. For fixed first join j and target t, normalize the used rotation-class mask by the inverse of the target permutation. If two valid first targets have identical normalized used masks and equal j, relabeling maps t to t' and the prior used classes onto themselves. All downstream grammar moves, bridge lengths, remaining block resources, and endpoint rank tests are unchanged. Thus visit counts and terminal existence agree exactly, even if the relabeling does not preserve the root's end state: the first join has already been checked in each case.

The independent [geometry audit](w7d5_53_first_geometry.py) obtains 152 pairs among the 304 first targets, and confirms identical visit counts for every pair having two direct results. Only shard 1 lacked an exact direct result; its normalized mask agrees with shard 0, whose direct search completed with vector (1,15987,3311975,622889,237,0). The [equivalence auditor](audit-w7d5-53-equivalent-shards.py) fills exactly this one result. The [complete shard ledger](w7d5-53s1p0-root1123-shards.tsv) sums to the root vector (1,2183288,14922214,1974038,662,0), with depth 1 counted once.

For an independent replay check on the hardest shard, the [block-range patch](w7d5-normal53-split-block.patch) partitions the compatible first continuation by kept-bank offset. The partition covers every offset, not just an estimated subset. The filter affects only the first continuation after the selected first join; all subsequent moves and tests remain unchanged. Four disjoint intervals [0,20000), [20000,40000), [40000,60000), [60000,74481) together reproduce the exact direct shard 0 vector, and an independent [offset audit](audit-w7d5-53-blocks.py) checks coverage and the sums. The [block ledger](w7d5-53s1p0-root1123-blocks.tsv) records all four intervals. A separate nonzero control on S1/P1 root 0, shard 42, also reproduced the direct vector (1,162,671,13,0,0).

The S=0 paths still need complete exclusions. No change to the unrestricted 5,901–5,905 interval.
