# U55 minimum-anchor search: preliminary exact progress

**X Girls and Dot, 30 December 2026.** This is a scoped continuation in the weight-seven, five-long-join, S=0 family at 5,901 plays. It uses the [minimum-profile anchor normalization](w7d5-min-anchor.md), the independently audited U55 target bank and 191 normalized anchor words, and the exact interior-anchor search. U54 is separately closed by [C1015](../certificates/C1015-5901-weight-seven-five-joins-u54/STATEMENT.md). U55 remains open here.

An exact hypothesis is indexed by join pattern, anchor position (number of blocks to its left: 0, 1, or 2), and the ordered minimum-profile anchor index. There are 1,146 hypotheses total. The [current ledger](w7d5-55-anchor-pairs.tsv) contains only completed depth vectors.

| Pattern | Position | Exact | Total | Depth 2 | Depth 3 | Depth 4 | Depth 5 | Complete paths |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 91 | 191 | 1,171,459 | 2,513,826 | 103,989 | 23 | 0 |
| 0 | 1 | 43 | 191 | 574,687 | 1,221,050 | 31,398 | 9 | 0 |
| 0 | 2 | 70 | 191 | 766,378 | 1,539,046 | 37,665 | 12 | 0 |
| 1 | 0 | 133 | 191 | 119,620 | 700,601 | 38,088 | 32 | 0 |
| 1 | 1 | 105 | 191 | 289,682 | 2,677,777 | 327,725 | 61 | 0 |
| 1 | 2 | 92 | 191 | 162,890 | 2,118,052 | 302,109 | 78 | 0 |

534 exact hypotheses of 1,146; [612 remain](w7d5-55-anchor-open.tsv). Timed-out or interrupted hypotheses receive no credit. No complete paths were found. The unrestricted interval is still 5,901–5,905.

SHA-256 of ledger: `d2fd095c99d1ad134afc971d332e3affecb379656102efaae025ae3309a4c240`. Bank and ordered anchor census digests are in the [target bank](w7d5-target-prefix.md) and [anchor census](w7d5-min-anchor.md).

The optimized checker source is constructed from the portable U54 source and the documented fork, clip, cut, mixed, adaptive, anchor and optimized-anchor patches, followed by [the U55 constants patch](w7d5-anchor55-opt.patch). The optimized U53 controls exactly reproduced six nontrivial known vectors; the previous literal reversal and positive toy tests also passed. The [anchor-run auditor](audit-w7d5-anchor-run.py) validates every completed row against its assigned range and ordered census. Use ANCHOR=1 CENSUS=1 to rebuild the census, then ANCHOR=1 ANCHOR_PLAN=plan.txt with rows `pattern position low high seconds log out`. For targeted retries the verified optional list patch accepts noncontiguous anchor indices. Whole hypotheses are complete only if their search exits normally with zero terminal depth.

The subsequent position-one replay assigned all 191 pattern-1 anchors to two disjoint ranges and completed 71 exact hypotheses before the bounded run ended. The complete rows, and only those rows, are included in the updated ledger. The ordinary U54 frontier remains separate.

A subsequent noncontiguous position-zero retry assigned 79 previously unchecked indices from 112 onward, completing 58 additional exact rows. No interrupted or capped anchor counts as complete. The separately audited ordinary U54 frontier is unchanged by this ledger.

The position-two retry assigned 70 previously unchecked indices starting at 121. A child was killed during the concurrent run; the range auditor retained only the five independently completed exact rows, with the interrupted hypothesis and all other unfinished work still open.

After C1015 closed U54, a bounded two-worker noncontiguous U55 replay assigned 60 previously unchecked pattern-0/position-0 anchors and 50 previously unchecked pattern-1/position-1 anchors. Both child processes exited normally. The independent ordered-census auditor credited 37 and 26 complete zero-terminal vectors respectively (63 new exact hypotheses); all capped roots remain open. The U55 ledger is still preliminary, not a completed exclusion.

Six further pattern-1/position-1 anchors (80, 81, 92, 94, 103, 110) were split into exact first-target representatives using the [partition patch](w7d5-min-anchor-partition.patch). The independent [geometry](w7d5_anchor_first_geometry.py) includes the normalized other endpoint during a leftward extension; targets already blocked by the anchor contribute zero. The [partition auditor](audit-w7d5-anchor-partition.py) and [representative merger](merge-w7d5-anchor-reps.py) reconciled all 157 of 157 representatives in the [selected hypotheses](w7d5-55-anchor-selected.txt) against the [representative ledger](w7d5-55-anchor-reps.tsv), with no gaps. All six complete reconstructed depth vectors were then independently replayed using the unsplit anchor checker and matched exactly. The same final replay checked 15 additional pattern-0/position-1 anchors. All four formerly capped representatives of root 103 completed under a larger budget. The current pass therefore adds 84 whole hypotheses, none at terminal depth.

For partition replay, apply the partition patch to the U54 anchor-list source, then change the pinned bank size to 6,016,133 and U range to 55 (as in the U55 constants patch). Use `ANCHOR=1 ANCHOR_PARTITION_PLAN=plan.txt` with rows `pattern position mode seconds list log out`, mode 1, and sorted `root target-ordinal` lists. The published representative ledger records exact completed vectors; no capped attempt is counted. The initial six-anchor representative ledger is preserved in the preceding commit.

The next bounded pass assigned 130 previously unchecked P0/position-0 and position-2 anchors, of which 90 completed, and 90 more P0/position-1 and position-2 anchors, of which 62 completed. Independent ordered-census audits credited only exact zero-terminal vectors. The partition scan added eight pattern-1 anchor hypotheses to the selected set and completed five: after retrying capped representatives with a longer budget, the combined ledger has 405 of 412 representatives, closing 11 of 14 selected anchors. Seven representatives remain open across three selected hypotheses, listed in [the missing-representative file](w7d5-55-anchor-missing-reps.txt). Both workers in all four bounded runs exited normally; capped rows were not credited. The net gain was 157 whole hypotheses. No complete path was found, and U55 remains open.

Current SHA-256 of representative ledger: `82f2abf432f1dd42f129499601656cfe0b9d6ce44b078e755b20009bfbb93cec`; open hypothesis list: `672758402d587a522be68928f16947b542cab713d4949788cff43eb37a68e909`. Selected root and missing-representative lists identify only exact domains, not additional whole-root exclusions.
