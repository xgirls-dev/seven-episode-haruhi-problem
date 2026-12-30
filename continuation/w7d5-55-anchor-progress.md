# U55 minimum-anchor search: preliminary exact progress

**X Girls and Dot, 30 December 2026.** This is a scoped continuation in the weight-seven, five-long-join, S=0 family at 5,901 plays. It uses the [minimum-profile anchor normalization](w7d5-min-anchor.md), the independently audited U55 target bank and 191 normalized anchor words, and the exact interior-anchor search. The ordinary U54 continuation remains separate; neither deficit is closed here.

An exact hypothesis is indexed by join pattern, anchor position (number of blocks to its left: 0, 1, or 2), and the ordered minimum-profile anchor index. There are 1,146 hypotheses total. The [initial ledger](w7d5-55-anchor-pairs.tsv) contains only completed depth vectors.

| Pattern | Position | Exact | Total | Depth 2 | Depth 3 | Depth 4 | Depth 5 | Complete paths |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 191 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 191 | 0 | 0 | 0 | 0 | 0 |
| 0 | 2 | 0 | 191 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 75 | 191 | 74,863 | 515,406 | 29,055 | 27 | 0 |
| 1 | 1 | 0 | 191 | 0 | 0 | 0 | 0 | 0 |
| 1 | 2 | 84 | 191 | 95,936 | 609,489 | 28,098 | 30 | 0 |

159 exact hypotheses of 1,146; 987 remain. Timed-out or interrupted hypotheses receive no credit. No complete paths were found. The unrestricted interval is still 5,901–5,905.

SHA-256 of ledger: `02987155f0b4c9f847f78361b46ffb99f339c8ef21a9076b99962292996be1f2`. Bank and ordered anchor census digests are in the [target bank](w7d5-target-prefix.md) and [anchor census](w7d5-min-anchor.md).

The optimized checker source is constructed from the portable U54 source and the documented fork, clip, cut, mixed, adaptive, anchor and optimized-anchor patches, followed by [the U55 constants patch](w7d5-anchor55-opt.patch). The optimized U53 controls exactly reproduced six nontrivial known vectors; the previous literal reversal and positive toy tests also passed. The [anchor-run auditor](audit-w7d5-anchor-run.py) validates every completed row against its assigned range and ordered census. Use ANCHOR=1 CENSUS=1 to rebuild the census, then ANCHOR=1 ANCHOR_PLAN=plan.txt with rows `pattern position low high seconds log out`. For targeted retries the verified optional list patch accepts noncontiguous anchor indices. Whole hypotheses are complete only if their search exits normally with zero terminal depth.
