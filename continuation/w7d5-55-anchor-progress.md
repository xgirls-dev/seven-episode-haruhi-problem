# U55 minimum-anchor search: preliminary exact progress

**X Girls and Dot, 30 December 2026.** This is a scoped continuation in the weight-seven, five-long-join, S=0 family at 5,901 plays. It uses the [minimum-profile anchor normalization](w7d5-min-anchor.md), the independently audited U55 target bank and 191 normalized anchor words, and the exact interior-anchor search. The ordinary U54 continuation remains separate; neither deficit is closed here.

An exact hypothesis is indexed by join pattern, anchor position (number of blocks to its left: 0, 1, or 2), and the ordered minimum-profile anchor index. There are 1,146 hypotheses total. The [initial ledger](w7d5-55-anchor-pairs.tsv) contains only completed depth vectors.

| Pattern | Position | Exact | Total | Depth 2 | Depth 3 | Depth 4 | Depth 5 | Complete paths |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 191 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 191 | 0 | 0 | 0 | 0 | 0 |
| 0 | 2 | 0 | 191 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 133 | 191 | 119,620 | 700,601 | 38,088 | 32 | 0 |
| 1 | 1 | 71 | 191 | 65,809 | 308,601 | 16,885 | 25 | 0 |
| 1 | 2 | 89 | 191 | 103,953 | 684,074 | 32,223 | 30 | 0 |

293 exact hypotheses of 1,146; 853 remain. Timed-out or interrupted hypotheses receive no credit. No complete paths were found. The unrestricted interval is still 5,901–5,905.

SHA-256 of ledger: `74c3ce1f431c3aa3b37d12d14ed49789d50c54115a4a8a5b2d7d3bb33204463b`. Bank and ordered anchor census digests are in the [target bank](w7d5-target-prefix.md) and [anchor census](w7d5-min-anchor.md).

The optimized checker source is constructed from the portable U54 source and the documented fork, clip, cut, mixed, adaptive, anchor and optimized-anchor patches, followed by [the U55 constants patch](w7d5-anchor55-opt.patch). The optimized U53 controls exactly reproduced six nontrivial known vectors; the previous literal reversal and positive toy tests also passed. The [anchor-run auditor](audit-w7d5-anchor-run.py) validates every completed row against its assigned range and ordered census. Use ANCHOR=1 CENSUS=1 to rebuild the census, then ANCHOR=1 ANCHOR_PLAN=plan.txt with rows `pattern position low high seconds log out`. For targeted retries the verified optional list patch accepts noncontiguous anchor indices. Whole hypotheses are complete only if their search exits normally with zero terminal depth.

The subsequent position-one replay assigned all 191 pattern-1 anchors to two disjoint ranges and completed 71 exact hypotheses before the bounded run ended. The complete rows, and only those rows, are included in the updated ledger. The ordinary U54 frontier remains separate.

A subsequent noncontiguous position-zero retry assigned 79 previously unchecked indices from 112 onward, completing 58 additional exact rows. No interrupted or capped anchor counts as complete. The separately audited ordinary U54 frontier is unchanged by this ledger.

The position-two retry assigned 70 previously unchecked indices starting at 121. A child was killed during the concurrent run; the range auditor retained only the five independently completed exact rows, with the interrupted hypothesis and all other unfinished work still open.
