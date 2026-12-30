# U55 minimum-anchor search: preliminary exact progress

**X Girls and Dot, 30 December 2026.** This is a scoped continuation in the weight-seven, five-long-join, S=0 family at 5,901 plays. It uses the [minimum-profile anchor normalization](w7d5-min-anchor.md), the independently audited U55 target bank and 191 normalized anchor words, and the exact interior-anchor search. U54 is separately closed by [C1015](../certificates/C1015-5901-weight-seven-five-joins-u54/STATEMENT.md). U55 remains open here.

An exact hypothesis is indexed by join pattern, anchor position (number of blocks to its left: 0, 1, or 2), and the ordered minimum-profile anchor index. There are 1,146 hypotheses total. The [current ledger](w7d5-55-anchor-pairs.tsv) contains only completed depth vectors.

| Pattern | Position | Exact | Total | Depth 2 | Depth 3 | Depth 4 | Depth 5 | Complete paths |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 136 | 191 | 1,450,827 | 2,813,319 | 108,631 | 23 | 0 |
| 0 | 1 | 124 | 191 | 1,280,454 | 2,339,134 | 83,445 | 17 | 0 |
| 0 | 2 | 101 | 191 | 964,576 | 1,814,440 | 60,354 | 20 | 0 |
| 1 | 0 | 133 | 191 | 119,620 | 700,601 | 38,088 | 32 | 0 |
| 1 | 1 | 107 | 191 | 844,380 | 8,073,236 | 2,340,955 | 606 | 0 |
| 1 | 2 | 93 | 191 | 560,044 | 10,712,657 | 1,521,592 | 622 | 0 |

694 exact hypotheses of 1,146; [452 remain](w7d5-55-anchor-open.tsv). Timed-out or interrupted hypotheses receive no credit. No complete paths were found. The unrestricted interval is still 5,901–5,905.

SHA-256 of ledger: `66e520bf40683d5aa80d31058357650921f3d948bf152e6c7700e4d543f7a9a7`. Bank and ordered anchor census digests are in the [target bank](w7d5-target-prefix.md) and [anchor census](w7d5-min-anchor.md).

The optimized checker source is constructed from the portable U54 source and the documented fork, clip, cut, mixed, adaptive, anchor and optimized-anchor patches, followed by [the U55 constants patch](w7d5-anchor55-opt.patch). The optimized U53 controls exactly reproduced six nontrivial known vectors; the previous literal reversal and positive toy tests also passed. The [anchor-run auditor](audit-w7d5-anchor-run.py) validates every completed row against its assigned range and ordered census. Use ANCHOR=1 CENSUS=1 to rebuild the census, then ANCHOR=1 ANCHOR_PLAN=plan.txt with rows `pattern position low high seconds log out`. For targeted retries the verified optional list patch accepts noncontiguous anchor indices. Whole hypotheses are complete only if their search exits normally with zero terminal depth.

The subsequent position-one replay assigned all 191 pattern-1 anchors to two disjoint ranges and completed 71 exact hypotheses before the bounded run ended. The complete rows, and only those rows, are included in the updated ledger. The ordinary U54 frontier remains separate.

A subsequent noncontiguous position-zero retry assigned 79 previously unchecked indices from 112 onward, completing 58 additional exact rows. No interrupted or capped anchor counts as complete. The separately audited ordinary U54 frontier is unchanged by this ledger.

The position-two retry assigned 70 previously unchecked indices starting at 121. A child was killed during the concurrent run; the range auditor retained only the five independently completed exact rows, with the interrupted hypothesis and all other unfinished work still open.

After C1015 closed U54, a bounded two-worker noncontiguous U55 replay assigned 60 previously unchecked pattern-0/position-0 anchors and 50 previously unchecked pattern-1/position-1 anchors. Both child processes exited normally. The independent ordered-census auditor credited 37 and 26 complete zero-terminal vectors respectively (63 new exact hypotheses); all capped roots remain open. The U55 ledger is still preliminary, not a completed exclusion.

Six further pattern-1/position-1 anchors (80, 81, 92, 94, 103, 110) were split into exact first-target representatives using the [partition patch](w7d5-min-anchor-partition.patch). The independent [geometry](w7d5_anchor_first_geometry.py) includes the normalized other endpoint during a leftward extension; targets already blocked by the anchor contribute zero. The [partition auditor](audit-w7d5-anchor-partition.py) and [representative merger](merge-w7d5-anchor-reps.py) reconciled all 157 of 157 representatives in the [selected hypotheses](w7d5-55-anchor-selected.txt) against the [representative ledger](w7d5-55-anchor-reps.tsv), with no gaps. All six complete reconstructed depth vectors were then independently replayed using the unsplit anchor checker and matched exactly. The same final replay checked 15 additional pattern-0/position-1 anchors. All four formerly capped representatives of root 103 completed under a larger budget. The current pass therefore adds 84 whole hypotheses, none at terminal depth.

For partition replay, apply the partition patch to the U54 anchor-list source, then change the pinned bank size to 6,016,133 and U range to 55 (as in the U55 constants patch). Use `ANCHOR=1 ANCHOR_PARTITION_PLAN=plan.txt` with rows `pattern position mode seconds list log out`, mode 1, and sorted `root target-ordinal` lists. The published representative ledger records exact completed vectors; no capped attempt is counted. The initial six-anchor representative ledger is preserved in the preceding commit.

The next bounded pass assigned 130 previously unchecked P0/position-0 and position-2 anchors, of which 90 completed, and 90 more P0/position-1 and position-2 anchors, of which 62 completed. Independent ordered-census audits credited only exact zero-terminal vectors. The partition scan added eight pattern-1 anchor hypotheses to the selected set and completed five: after retrying capped representatives with a longer budget, the combined ledger has 405 of 412 representatives, closing 11 of 14 selected anchors. Seven representatives were left open across three selected hypotheses in that pass. Both workers in all four bounded runs exited normally; capped rows were not credited. The net gain was 157 whole hypotheses. No complete path was found, and U55 remains open.

The preceding commit retains those exact partial ledgers. Selected root and missing-representative lists identify only exact domains, not additional whole-root exclusions.

In the next pass, all seven remaining representatives were split into half-open kept-bank intervals (mode 2). The first run completed 78 intervals and left two gaps; eight-way subdivision of each gap completed all 16 residual intervals. The [block auditor and merger](merge-w7d5-anchor-blocks.py) reconciled 94 exact intervals over all 42,112,931 kept-bank slots of the seven [block targets](w7d5-55-anchor-block-targets.txt). The [interval ledger](w7d5-55-anchor-block-intervals.tsv) has no gaps. All 412 of 412 representatives are now complete for the 14 selected hypotheses. The newly complete (pattern, position, root) vectors are (1,1,72): (1,157544,2211430,793747,309,0), (1,1,74): (1,397154,3184029,1219483,236,0), and (1,2,74): (1,397154,8594605,1219483,544,0). The three attempted unsplit replay controls hit the 45-second cap and received no additional credit; this is an exact partition exclusion, not a completed fresh unsplit replay. Two fresh direct passes completed 95/126 and 62/80 previously unchecked P0 hypotheses. Total gain: 160 whole hypotheses, zero terminal paths. U55 is still open.

Current representative ledger SHA-256: `d31f0e210f15b4e947707245fb7e5ab12ae66cd9d86e96d4b91f975f17d55b16`; block intervals: `6aa89e8d33b5816993f78605782f46da8a1e54f55e8ce7ebc0201262b363f494`; open hypotheses: `08e8e0d9a364f5dffa0d18e4ad1b64ca0ba1b2a9425abf3d6b0661b969d46d2f`. The [missing representatives list](w7d5-55-anchor-missing-reps.txt) is empty for this selected subset, not for the entire U55 census.
