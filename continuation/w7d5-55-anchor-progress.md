# U55 minimum-anchor search: preliminary exact progress

**X Girls and Dot, 30 December 2026.** This is a scoped continuation in the weight-seven, five-long-join, S=0 family at 5,901 plays. It uses the [minimum-profile anchor normalization](w7d5-min-anchor.md), the independently audited U55 target bank and 191 normalized anchor words, and the exact interior-anchor search. U54 is separately closed by [C1015](../certificates/C1015-5901-weight-seven-five-joins-u54/STATEMENT.md). U55 remains open here.

An exact hypothesis is indexed by join pattern, anchor position (number of blocks to its left: 0, 1, or 2), and the ordered minimum-profile anchor index. There are 1,146 hypotheses total. The [current ledger](w7d5-55-anchor-pairs.tsv) contains only completed depth vectors.

| Pattern | Position | Exact | Total | Depth 2 | Depth 3 | Depth 4 | Depth 5 | Complete paths |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 145 | 191 | 3,397,925 | 10,053,980 | 391,518 | 719 | 0 |
| 0 | 1 | 146 | 191 | 3,898,693 | 11,237,263 | 337,032 | 216 | 0 |
| 0 | 2 | 143 | 191 | 2,955,832 | 8,531,717 | 254,564 | 101 | 0 |
| 1 | 0 | 171 | 191 | 4,121,349 | 61,787,317 | 11,476,200 | 3,971 | 0 |
| 1 | 1 | 162 | 191 | 2,957,338 | 30,959,199 | 5,717,648 | 1,425 | 0 |
| 1 | 2 | 160 | 191 | 2,687,449 | 39,510,349 | 5,806,010 | 1,548 | 0 |

927 directly replayed hypotheses of 1,146; [219 lack direct replay rows](w7d5-55-anchor-open.tsv). Timed-out or interrupted hypotheses receive no credit. No complete paths were found. The unrestricted interval is still 5,901–5,905.

SHA-256 of ledger: `9ebd24f7d2af9acdf7553b2b1289b5e380c1ae44253ffb32761e56180552ae5c`. Bank and ordered anchor census digests are in the [target bank](w7d5-target-prefix.md) and [anchor census](w7d5-min-anchor.md).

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

The preceding commit preserves the complete selected subset and its block partition; the block interval ledger remains unchanged.

The next pass completed 45 of 62 previously unchecked P0 hypotheses in a bounded direct replay (all previously unattempted P0 anchors have now had a first pass). The partition checker assigned 329 first-target representatives across ten additional P1 hypotheses and completed 283. A longer-budget retry completed 20 of 26 selected capped representatives. That pass ended with 715 of 741 exact representative rows and 21 of 24 selected hypotheses fully reconciled, with 26 representatives then open across three selected hypotheses. The net gain was 52 whole hypotheses, including seven via exact partition reconstruction. The new rows passed the ordered-census and representative auditors; all terminal counts are zero. U55 remains open. The preceding commit retains those exact ledgers.

A fresh execution environment independently rebuilt the original cap-13 profiles, target-filtered U55 bank and anchor checker using the repository source and patch sequence; all pinned digests matched (bank `b814753fcce8c94036bb2861567bc702fd0ebb9fe3af367122c15a9b917d536c`, ordered anchor census `343df7e43d5b66b109c06d746adf545a57b37d3a5399d835f0e09b8ca0688d4e`, independent ordered root-only list `00505b566911e6d2d2e1b550fd9a33f0025174ab48c459a84872813eb2232a7e`). The previously published 746-row ledger reconciled byte for byte against the rebuilt census. Six capped representatives were split into exact half-open intervals; one residual gap was split into eight and completed. The combined historical and new block ledger now contains 164 exact intervals covering 78,209,729 of 78,209,729 slots across 13 representative targets. The newly closed hypotheses include (1,0,74) and (1,2,72). A separate bounded scan completed 74 of 75 representatives for two further hypotheses, closing (1,0,31). Net gain: three whole hypotheses. That pass ended with 795 of 816 exact representative rows and 24 of 26 selected anchors complete, with 21 representatives then open. No capped row was credited, and U55 remains open.

The preceding commit retains those exact ledgers and block intervals.

The following pass added 30 P1 anchor hypotheses to the selected set through three first-target scans. The scans completed 287/294, 450/469, and 370/406 representatives respectively, followed by longer-budget retries of previously capped targets (7/8 and 10/20 exact). The combined representative ledger contains 1,919 of 1,985 exact rows, closing 50 of 56 selected hypotheses, for a net gain of 26 whole anchors. All completed rows reconcile against the pinned ordered census and exact first-target normalization. That pass ended with 66 missing representatives across six selected anchors and 371 full open hypotheses. All terminal counts remain zero. The previous exact block intervals are unchanged. The preceding commit preserves those exact ledgers.

## Local-frame acceleration and exact replay controls

The [local-frame patch](w7d5-anchor-local-frame.patch) is an exact coordinate change inside the anchor recursion, not an extra pruning assumption. Let t relabel the canonical word to its chosen target state. The old step builds the used-class union M ∪ t(B). The new step uses t⁻¹(M) ∪ B, where t⁻¹(M) was already computed for the overlap test. Relabeling commutes with every literal transition and class membership, and reversal permutes positions rather than labels, so it commutes with t⁻¹. During a leftward extension, the reserved opposite endpoint is reversed, relabeled, and reversed back to maintain the invariant at the turn. The accumulated label map restores absolute targets for witness traces. Resource sums, rank thresholds, first-target and interval domains are unchanged. Sibling frame and endpoint values are restored after each extension. Apply the patch after the U55 anchor-partition source has been built.

All six existing high-work interval controls (two at each anchor position) matched exactly; three existing whole-anchor controls (0,0,123), (1,1,64), (1,2,90) also matched exactly. The normalized-frame checker completed five new whole hypotheses, and each was independently replayed with the original fixed-frame unsplit checker: (1,1,83), (1,1,86), (1,1,87), (1,1,88), (1,2,130), all depth vectors equal. No performance ratio is claimed without a matched timing benchmark. The new patch and controls do not change the mathematical coverage of the search.

The bounded interval work closed P1 position-0 roots 10 and 42 and position-2 root 112. The accumulated ledger now has 336 exact intervals covering 246,661,453 of 246,661,453 slots across 41 representative targets, with no gap. Selected root77 intervals were also completed, while selected root77 as a whole remains open. The fresh normalized-frame first-target run completed 313 of 328 assigned representatives; five whole anchors were reconstructed, all independently replayed as above. Net gain: eight whole hypotheses. That pass ended with 2,260 of 2,313 exact representative rows, closing 58 of 64 selected hypotheses, with 53 targets open. All terminal counts are zero; U55 remains open. The preceding commit preserves those exact ledgers and block intervals.

The next local-frame pass added 18 selected P1 anchors via two fresh first-target batches (347/410 and 278/328 representatives completed). Targeted retries completed 14/15, 15/16, and 4/4 previously capped representatives; all four singleton gaps at roots 72, 129, 128 and 133 closed. The combined representative ledger has 2,918 of 3,051 exact rows, with 73 of 82 selected hypotheses closed. Fifteen further whole hypotheses are excluded, none with a terminal path. That pass ended with 133 open representatives across nine selected anchors and 348 whole hypotheses open. The prior block interval ledger is unchanged. The preceding commit retains those exact ledgers.

The following local-frame pass completed 16/18 capped representative retries and then both singleton gaps, closing two selected P1 anchors. The fresh first-target batch completed 301/328 representatives (six additional complete anchors), and the three newly created singleton gaps closed in a longer-budget retry. Two direct P0 batches at previously capped high-rank anchors completed 10/16 and 7/10 whole hypotheses, independently audited against the same ordered census. The net gain is 26 exact whole hypotheses. That pass ended with 3,240 of 3,379 exact rows, 82 of 90 selected anchors complete, and 139 open representative targets. All terminal counts are zero. Prior exact block intervals unchanged. The preceding commit retains those exact ledgers.

The next pass completed 10/20 and 1/20 previously capped P0 direct hypotheses. A targeted P1 retry completed nine of ten root103 representatives, then its final representative in a longer-budget run; the seven attempted root77 retries remained capped. A fresh first-target scan completed all 164 representatives of four further P1 position-2 anchors. The net gain was sixteen whole hypotheses: eleven via whole-anchor replay and five via complete representative partitions. That pass ended with 3,414 of 3,543 exact rows and 87 of 94 selected anchors closed, with 129 representative targets open. All terminal counts are zero. No new overall bound is claimed. The diminishing return in the second direct retry batch favors exact first-target/interval partitions over repeatedly increasing whole-root budgets. Prior interval ledger unchanged. The preceding commit retains those exact ledgers.

The next local-frame pass completed 446 of 507 representatives in its first fresh P1 batch, then eleven of twelve higher-budget retries. A mixed fresh/retry batch completed 197 of 206 representatives, and a subsequent nine-target retry completed all nine. A further 358-target scan is partially complete: at the 00:35 UTC checkpoint, 211 exact representatives had completed and 80 targets had not yet started. Only independently audited completed rows are credited; no capped, running or unstarted target is counted. That checkpoint held 4,288 of 4,613 exact representative rows and 104 of 119 selected anchors closed; 325 representative targets were then open. Net gain: seventeen whole hypotheses. All terminal depths remain zero. Prior exact block intervals unchanged. The preceding commit retains the exact bounded checkpoint.

## Bounded worker queue

The [worker-limit patch](w7d5-anchor-worker-limit.patch) adds an optional `ANCHOR_MAX_WORKERS` (1–8) to the anchor partition fork scheduler. It checks the entire plan, including all assignment disjointness and output path constraints, before forking. At most the specified number of children run concurrently, and a completed child frees a slot for the next job. The initialized immutable bank and geometry are reused by all jobs. A nonzero child exit stops further scheduling; partial/capped work receives only audited completed-row credit. This is a scheduling change, not a change to the enumerated domains or depth vectors. A seven-job mixed plan with two workers reproduced all three known block controls, one per anchor position, exactly; every child exited normally. Apply after the local-frame patch. The larger validation limit with explicit worker cap is 32 jobs.

The previously incomplete scan finished, adding 52 more exact representatives without closing an additional whole anchor. The present pass completed both sets of selected root77 slices, resulting in 527 exact intervals across 49 representative targets and 294,790,517/294,790,517 covered kept-bank offsets. No gaps remain within those selected representatives. Four queued fresh/retry batches completed 438/440, 354/369, 175/176 and 336/360 fresh representatives, respectively; all targeted higher-budget retries in the same plans completed (4, 2, 15 and 1). The representative ledger now has 5,673 of 5,958 exact rows, closing 132 of 149 selected hypotheses. Twenty-eight additional whole hypotheses are excluded; all terminal depth counts remain zero. [285 representative targets](w7d5-55-anchor-missing-reps.txt) remain across seventeen selected hypotheses, and the total open anchor count is 261. U55 remains open. That checkpoint's representative SHA-256 `70cb531993364126121c63764150ce60cfc180215f4b1d756b986eecbadea537`; block interval ledger `fec6ecb0255efa9b797e3743060f967c58faf929ddc4ad07d7386e1ac3d88c4b`; open hypotheses `cc1cab18f49b5c7fbc8ed15da551c2bc647dc39f1e8cbb0ecfd886555a1672a9`.


The next bounded queue pass completed 197/245 and 230/230 fresh representatives in pattern 1, and both singleton retries at root 173. A second queued scan completed 436/498 and 415/480 fresh representatives. Longer retries at position zero completed 7/8 and 12/13 remaining representatives for roots 32 and 112 respectively; each has one unresolved representative. A separate interval replay completed all 28 intervals of root 77, position 2, target 1, extending the block ledger to 555 exact intervals over 300,806,650/300,806,650 kept-bank offsets across 50 targets. All worker processes exited normally. Independent auditors and literal geometry mergers reconciled 6,973 of 7,411 representative rows, closing 156 of 179 selected hypotheses. Net gain: 24 whole hypotheses, all zero at terminal depth. At that checkpoint, 438 representative targets were open across 23 selected anchors, and 237 whole hypotheses remained overall. No new global bound is claimed. Representative SHA-256 `6a9f4825f202f7d981b3c4c0cd79b1fb1c46b964050e867ca1214eebcb312003`; block interval ledger `f853228849086507c1688f97e4706dc6fe4f5b8712aa701695e1c37cd9c55fca`; open hypotheses `d6cf2000abcf79995a23975ee2c9f6512abc9076596bfb0b098e89813246721d`. The preceding commit retains its exact ledgers.


The next bounded mixed queues completed 146/153, 148/149, 297/298, 206/249 and 354/399 previously untested pattern-1 representatives. All ten selected longer-budget retries completed. A separate exact interval replay closed the remaining root 32 and root 112 representatives and four of root 176's targets (10, 16, 36 and 37), adding 149 verified intervals. The accumulated interval ledger now contains 704 intervals over 336,903,448/336,903,448 kept-bank offsets across 56 complete representative targets. Every child exited normally. Independent ordered-census and literal-geometry audits reconciled 8,140 of 8,659 representative rows, closing 174 of 204 selected hypotheses. Net gain: eighteen whole hypotheses, all with zero terminal counts. There are 519 open representative targets across 30 selected hypotheses; At that checkpoint, 219 whole anchor hypotheses remained overall. No global lower-bound improvement is claimed. Representative SHA-256 `56df0e04664784599822653d6b780224111d4e6f51acec08e1c35566257c1b33`; block interval ledger `e8fa657d2937035ee50575e2146178aa09d15a457e96f2f07f593e4e61e48e60`; open hypotheses `753366122ec6951aab26c73083581852241724cbe368e7fd3e7dae0ff0d4e2de`. The preceding commit preserves the exact prior ledgers.


## Separate positive-profile anchor route for root 176

For the difficult zero-profile anchor, a minimum-rank positive-profile block can instead be selected while requiring at least one zero-profile block elsewhere. The [proof of the reduction, independent census, exact checker and alternate ledger](w7d5-55-zero-anchor.md) cover the union of the six original root-176 hypotheses. At this checkpoint, 1,343 of 2,244 alternate hypotheses are excluded; no terminal path was found. These are separate counts, not 1,343 additional original hypotheses, and the original U55 ledger remains 927 of 1,146. The unrestricted range is unchanged.


## Special-profile re-anchoring closes rank six

[C1016](../certificates/C1016-5901-u55-special-rank6/STATEMENT.md) generalizes the positive-profile anchor to a designated nonzero special profile. The complete rank-six alternate census has 24 words and 144 pattern/position/word hypotheses. Both fast and independently checked resource-oracle replays completed every row with matching exact depth vectors and zero terminal paths. The packaged verifier was run against the pinned existing bank, including an uncapped fast replay and an uncapped oracle replay, and passed. All six original rank-six root-0 hypotheses are excluded. Four already had direct rows; the two additional hypotheses are identified in the [certificate closure ledger](w7d5-55-anchor-closures.tsv). The old direct ledger is preserved unchanged (927 exact vectors); its open list remains the complement of direct rows, not the actual proof frontier. The [effective frontier](w7d5-55-anchor-frontier.tsv) now contains 217 open original hypotheses. Coverage is 929 of 1,146, counting these two certificate-closed rows only once. The unrestricted range remains 5,901–5,905. Alternate zero-root coverage is separate and unchanged.


## Rank five also excluded by special-profile re-anchoring

[C1017](../certificates/C1017-5901-u55-special-rank5/STATEMENT.md) applies the same theorem at special profile (0,4,0), rank five. The independent ordered census has 52 words and 312 pattern/position/word hypotheses. The complete resource-oracle search and uncapped fast replay both completed every row with exactly matching depth vectors and zero terminal paths. All six original root-14 hypotheses are excluded. The direct ledger still contains 927 exact vectors; the [certificate closure ledger](w7d5-55-anchor-closures.tsv) now contains eight distinct additional hypotheses from C1016 and C1017. The [effective frontier](w7d5-55-anchor-frontier.tsv) contains 211 open original hypotheses. Total coverage is 935 of 1,146. The alternate zero-root counts are separate and unchanged. The unrestricted range remains 5,901–5,905.


## Rank four excluded by special-profile re-anchoring

[C1018](../certificates/C1018-5901-u55-special-rank4/STATEMENT.md) applies the same theorem at special profile (0,3,0), rank four. The independent ordered census has 79 words and 474 pattern/position/word hypotheses. The complete resource-oracle search, including longer retries of the only thirteen capped rows, and uncapped fast replay both completed every row with exactly matching depth vectors and zero terminal paths. All six original root-17 hypotheses are excluded. The direct ledger still contains 927 exact vectors; the [certificate closure ledger](w7d5-55-anchor-closures.tsv) now contains fourteen distinct additional hypotheses from C1016–C1018. The [effective frontier](w7d5-55-anchor-frontier.tsv) contains 205 open original hypotheses. Total coverage is 941 of 1,146. The separate alternate zero-root count is unchanged. The unrestricted range remains 5,901–5,905.


## Grouped-profile re-anchoring

The [rank-12–15 grouped special-profile reduction](w7d5-55-special-ranks12-15.md) uses an exact set of attainable special-profile resource sums and a minimum nonspecial anchor, with independent resource-oracle controls. It has 655 of 708 alternate hypotheses excluded, with 53 still open. This covers a separate union of 47 still-open original hypotheses if completed, but does not yet add any certificate closures. The original 941/1,146 coverage and unrestricted 5,901–5,905 range are unchanged.


## Grouped-profile pattern P1 closed

[C1019](../certificates/C1019-5901-u55-special-ranks12-15-p1/STATEMENT.md) excludes all rank-12–15 hypotheses for P1. All 354 oracle vectors, including nine partitioned roots reconstructed from 389 representative targets and 24 gap-free exact block intervals, matched the independent uncapped cached fast replay byte for byte. The packaged smoke audit passed on the pinned existing bank. This closes 23 distinct original P1 hypotheses. The original direct ledger stays at 927 exact vectors; the [certificate closures](w7d5-55-anchor-closures.tsv) now contain 37 additional distinct hypotheses, for 964 of 1,146 covered and [182 remaining](w7d5-55-anchor-frontier.tsv). Group P0 partial coverage is 314/354, leaving 40 alternate P0 hypotheses. The unrestricted range remains 5,901–5,905.

## P0 nested two-interval proof

[C1020](../certificates/C1020-5901-u55-dual-ranks12-15-51-52-p0/STATEMENT.md) excludes twelve of the remaining forty grouped P0 alternative anchors by a two-required-interval resource predicate and 120 independent exact replay vectors. The grouped effective frontier is 28, but the original effective frontier remains 182, with 964/1,146 covered. No new unrestricted lower bound.

## P0 rank-53 nested proof

[C1021](../certificates/C1021-5901-u55-dual-ranks12-15-53-p0/STATEMENT.md) excludes nine more grouped P0 alternative anchors through 300 independently checked and exactly replayed dual-anchor hypotheses. The grouped effective frontier is 19, but the original effective frontier remains 182, with 964/1,146 covered. No new unrestricted lower bound.

## P0 rank-17 nested proof

[C1022](../certificates/C1022-5901-u55-dual-ranks12-15-17-p0/STATEMENT.md) excludes six more grouped P0 alternative anchors through 303 independently checked and exactly replayed dual-anchor hypotheses. The grouped effective frontier is 13, but the original effective frontier remains 182, with 964/1,146 covered. No new unrestricted lower bound.

## P0 rank-27 nested proof

[C1023](../certificates/C1023-5901-u55-dual-ranks12-15-27-p0/STATEMENT.md) excludes one more grouped P0 alternative anchor through 153 independently checked and exactly replayed dual-anchor hypotheses. The grouped effective frontier is 12, but the original effective frontier remains 182, with 964/1,146 covered. No new unrestricted lower bound.

## Grouped ranks 12–15 complete for both patterns

[C1024](../certificates/C1024-5901-u55-special-ranks12-15-p0/STATEMENT.md) accounts for all remaining P0 alternatives by 326 exact direct vectors and 28 nested exclusions. All 3,366 representatives of the last twelve direct roots were independently reconstructed, and all 326 direct vectors exactly matched uncapped replay. The complete grouped family (C1019 P1, C1024 P0) excludes 47 previously open original hypotheses. There are now 927 exact original vectors and 61 distinct certificate closures, making 988 of 1,146 original U55 hypotheses covered and [158 remaining](w7d5-55-anchor-frontier.tsv). No change to unrestricted interval 5,901–5,905.

## Grouped ranks 18–19 complete

[C1025](../certificates/C1025-5901-u55-special-ranks18-19/STATEMENT.md) covers all 444 alternate cases across P0 and P1. The 443 initial exact oracle rows and the single recovered capped row match the independently compiled uncapped replay exactly. This closes 15 original hypotheses (12 P0, three P1). Original U55 coverage is now 1,003 of 1,146 (927 direct and 76 certificate closures); [143 remain](w7d5-55-anchor-frontier.tsv). No change to unrestricted 5,901–5,905 interval.

## Grouped ranks 20–22 complete

[C1026](../certificates/C1026-5901-u55-special-ranks20-22/STATEMENT.md) covers all 162 alternate cases across both join patterns. Every oracle vector exactly matches the separately compiled uncapped replay. This closes six original P1 hypotheses, bringing original U55 coverage to 1,009 of 1,146 (927 direct and 82 certificate closures); [137 remain](w7d5-55-anchor-frontier.tsv). No change to unrestricted 5,901–5,905 interval.

## Grouped ranks 23–26 complete

[C1027](../certificates/C1027-5901-u55-special-ranks23-26/STATEMENT.md) covers all 498 alternate cases across both join patterns. The 486 initial exact oracle rows and 12 recovered capped rows exactly match the separately compiled uncapped replay. This closes sixteen original hypotheses (12 P0, four P1), bringing original U55 coverage to 1,025 of 1,146 (927 direct and 98 certificate closures); [121 remain](w7d5-55-anchor-frontier.tsv). No change to unrestricted 5,901–5,905 interval.

## Grouped ranks 2–3, nested ranks 12–17 exclusion

[C1028](../certificates/C1028-5901-u55-dual-ranks2-3-12-17/STATEMENT.md) covers 738 dual-anchor hypotheses with exact oracle and uncapped fast agreement, excluding 34 grouped alternates whose minimum nonspecial rank is 12–17. The parent group [2,3] has 975 completed direct oracle rows (independent bulk fast replay still pending) and 34 nested certificate closures; [119 alternate hypotheses remain](w7d5-55-group2-3-frontier.tsv). The original U55 frontier remains 121, with 1,025/1,146 covered; no additional original or global lower bound is claimed.

## Grouped ranks 2–3, nested ranks 51–53 exclusion

[C1029](../certificates/C1029-5901-u55-dual-ranks2-3-51-53/STATEMENT.md) covers all 840 dual-anchor paths with exact oracle and uncapped fast agreement, excluding 54 grouped alternates whose minimum nonspecial rank is 51–53. The group now has 975 direct oracle rows and 88 nested certificate closures (C1028 and C1029); [65 alternate hypotheses remain](w7d5-55-group2-3-frontier.tsv). No additional original or global lower bound is claimed: 1,025/1,146 original U55 hypotheses covered.

## Grouped ranks 51–52 complete

[C1030](../certificates/C1030-5901-u55-special-ranks51-52/STATEMENT.md) covers all 624 alternate cases across both join patterns. The 580 exact direct roots and 44 reconstructed roots (8,179 exact representative shards, including 56 longer-budget retries) match the uncapped independent replay byte for byte. Eighteen P0 and twelve P1 original hypotheses are now excluded; original U55 coverage is 1,055/1,146 (927 direct and 128 certificate closures), with [91 remaining](w7d5-55-anchor-frontier.tsv). The unrestricted interval remains 5,901–5,905.

## Grouped ranks 2–3, nested ranks 25–27 exclusion

[C1031](../certificates/C1031-5901-u55-dual-ranks2-3-25-27/STATEMENT.md) covers 414 dual-anchor cases; every oracle vector matches the independent uncapped fast replay. In addition, all 975 earlier direct-oracle parent vectors now independently replay exactly. The group has 975 exact direct vectors plus 99 certificate closures (C1028, C1029, C1031), leaving [54 alternate hypotheses](w7d5-55-group2-3-frontier.tsv). The original U55 effective count remains 1,055/1,146.

## Grouped ranks 9–10 P0, nested ranks 12–17 exclusion

[C1032](../certificates/C1032-5901-u55-dual-ranks9-10-12-17-p0/STATEMENT.md) covers 327 dual-anchor cases with exact oracle and independent uncapped fast agreement. The parent group P0 has 317 direct independently replayed vectors and 13 nested certificate closures. [Twenty-one alternate hypotheses remain](w7d5-55-group9-10-p0-frontier.tsv) out of 351. No additional original U55 or unrestricted lower bound is claimed.

## Grouped ranks 9–10 P0, nested ranks 51–53 exclusion

[C1033](../certificates/C1033-5901-u55-dual-ranks9-10-51-53-p0/STATEMENT.md) covers 312 dual-anchor hypotheses with exact oracle and uncapped fast agreement, excluding thirteen further grouped P0 alternates. The group has 317 direct vectors and 26 nested certificate closures, leaving [eight of 351 P0 alternatives](w7d5-55-group9-10-p0-frontier.tsv). No additional original or global lower bound.

## Grouped ranks 9–10 P0 complete

[C1034](../certificates/C1034-5901-u55-special-ranks9-10-p0/STATEMENT.md) covers all 351 P0 alternatives. The 325 exact direct rows include eight independently reconstructed roots from 2,256 first-target representatives; the 26 nested exclusions come from C1032 and C1033. Six original P0 hypotheses are now excluded, bringing U55 coverage to 1,061/1,146 (927 direct and 134 certificate closures); [85 remain](w7d5-55-anchor-frontier.tsv). Overall interval stays 5,901–5,905.

## Rank 16 P1 complete

[C1035](../certificates/C1035-5901-u55-special-ranks16-16-p1/STATEMENT.md) gives all 63 alternate P1 cases with exact independent oracle and uncapped fast agreement. This closes two remaining original P1 hypotheses of rank 16. Original U55 coverage is now 1,063/1,146 (927 direct and 136 certificate exclusions); [83 remain](w7d5-55-anchor-frontier.tsv). No new unrestricted bound.

## Grouped rank 27 P0, nested ranks 51–53 exclusion

[C1036](../certificates/C1036-5901-u55-dual-rank27-ranks51-53-p0/STATEMENT.md) covers 312 dual-anchor cases with exact oracle and uncapped fast agreement. The parent group P0 has 257 direct independently replayed vectors and fourteen nested certificate closures. [Eight alternate hypotheses remain](w7d5-55-group27-p0-frontier.tsv) out of 279. No additional original U55 or unrestricted lower bound is claimed.

## Grouped rank 27 P0 complete

[C1037](../certificates/C1037-5901-u55-special-rank27-p0/STATEMENT.md) covers all 279 P0 alternatives. The 265 exact direct rows include eight independently reconstructed roots from 2,265 first-target representatives; the 14 nested exclusions come from C1036. Six original P0 hypotheses are now excluded, bringing U55 coverage to 1,069/1,146 (927 direct and 142 certificate closures); [77 remain](w7d5-55-anchor-frontier.tsv). Overall interval stays 5,901–5,905.

## Grouped rank 17, nested ranks 51–53 exclusion

[C1038](../certificates/C1038-5901-u55-dual-rank17-ranks51-53/STATEMENT.md) covers 1,122 dual-anchor hypotheses with exact oracle and independent uncapped fast agreement. The parent group has 1,151 direct independently replayed vectors and fifty-four nested certificate closures. [Forty-three alternate hypotheses remain](w7d5-55-group17-frontier.tsv) out of 1,248. No additional original or unrestricted lower bound is claimed.

## Grouped rank 17 complete

[C1039](../certificates/C1039-5901-u55-special-rank17/STATEMENT.md) covers all 1,248 alternate cases for both patterns. The 1,194 independently replayed direct rows include 43 reconstructed roots from 10,050 exact first-target representatives; 54 nested exclusions proved by C1038 are separate from direct vectors. Twelve original hypotheses (six P0 and six P1) are excluded, bringing U55 to 1,081/1,146 (927 direct original vectors and 154 certificate closures); [65 remain](w7d5-55-anchor-frontier.tsv). The unrestricted interval remains 5,901–5,905.

## Two original rank-65 anchors

[C1040](../certificates/C1040-5901-u55-rank65-two-original-anchors/STATEMENT.md) closes P0 root42 positions 0 and 1 (kept-bank offset 2,045,582). All 558 exact representative vectors, including three longer-budget retries, reconstruct the original vectors, which match independent uncapped replay. These two are in a separate original certificate rather than added to the historical 927 direct-vector ledger, so coverage is 1,083/1,146 (927 direct and 156 certificate closures); [63 remain](w7d5-55-anchor-frontier.tsv). No claim about position 2 or other rank-65 anchors. No new unrestricted bound.

## Original rank-53 P1 position-1 anchor

[C1041](../certificates/C1041-5901-u55-original-anchor-subset/STATEMENT.md) closes P1 root43 position 1 (kept-bank offset 2,104,547). The 49 exact representative shards, including a recovered capped target, match independent whole-root replay. This is one additional original certificate closure, bringing U55 coverage to 1,084/1,146 (927 historical direct vectors and 157 certificates); [62 remain](w7d5-55-anchor-frontier.tsv). No new unrestricted lower bound.

## Two more original U55 anchors

[C1042](../certificates/C1042-5901-u55-original-anchor-subset/STATEMENT.md) closes P0 root82 position 2 (rank 63) and P1 root43 position 2 (rank 53). All 343 first-target representative shards reconstruct the two original vectors, matching independent uncapped whole-root replay. Coverage becomes 1,086/1,146 (927 historical direct vectors and 159 certificate closures); [60 remain](w7d5-55-anchor-frontier.tsv). The unrestricted interval remains 5,901–5,905.

## Original rank-53 P0 position-0 anchor

[C1043](../certificates/C1043-5901-u55-original-anchor-subset/STATEMENT.md) closes P0 root43 position 0, with all 300 representative shards and independent uncapped replay matching exactly. Coverage becomes 1,087/1,146 (927 historical direct vectors and 160 certificate closures); [59 remain](w7d5-55-anchor-frontier.tsv). No new unrestricted bound.

## Original rank-55 P0 position-0 anchor

[C1044](../certificates/C1044-5901-u55-original-anchor-subset/STATEMENT.md) closes P0 root72 position 0, with all 278 representative shards and independent uncapped replay matching exactly. Coverage becomes 1,088/1,146 (927 historical direct vectors and 161 certificate closures); [58 remain](w7d5-55-anchor-frontier.tsv). No new unrestricted bound.

## Six further grouped [2,3] alternate hypotheses

[C1045](../certificates/C1045-5901-u55-group2-3-alt-subset/STATEMENT.md) closes six P1 position-0 grouped roots (15,38,66,140,143,149). All 230 representatives and independent uncapped replay agree exactly. The grouped [partial direct ledger](w7d5-55-group2-3-direct-partial.tsv) adds six to the historical 975 direct vectors; 99 nested closures remain unchanged. Grouped effective coverage is 1,080/1,128, leaving [48 alternate hypotheses](w7d5-55-group2-3-frontier.tsv). No new original closure or unrestricted bound.

## Seven more grouped [2,3] alternate hypotheses

[C1046](../certificates/C1046-5901-u55-group2-3-alt-subset/STATEMENT.md) closes seven more P1 grouped roots: position 0 root167, position 1 roots15,38,109,143,149,150. All 293 representatives match independent uncapped replay exactly. The grouped [partial direct ledger](w7d5-55-group2-3-direct-partial.tsv) now holds thirteen newly verified vectors, yielding 988 direct plus 99 nested, 1,087/1,128 total, [41 remaining](w7d5-55-group2-3-frontier.tsv). No new original closure or unrestricted bound.

## Six more grouped [2,3] alternate hypotheses

[C1047](../certificates/C1047-5901-u55-group2-3-alt-subset/STATEMENT.md) closes P1 position-0 root109 and position-2 roots66,109,143,149,150. All 228 representatives match independent uncapped replay exactly. The grouped [partial direct ledger](w7d5-55-group2-3-direct-partial.tsv) now holds nineteen newly verified vectors, yielding 994 direct plus 99 nested, 1,093/1,128 total, [35 remaining](w7d5-55-group2-3-frontier.tsv). No new original closure or unrestricted bound.

## Three more grouped [2,3] alternate hypotheses

[C1048](../certificates/C1048-5901-u55-group2-3-alt-subset/STATEMENT.md) closes P1 position-0 roots152 and172, position-1 root66. All 118 representatives match independent uncapped replay exactly. The grouped [partial direct ledger](w7d5-55-group2-3-direct-partial.tsv) now holds twenty-two newly verified vectors, yielding 997 direct plus 99 nested, 1,096/1,128 total, [32 remaining](w7d5-55-group2-3-frontier.tsv). No new original closure or unrestricted bound.

## Original P0 rank-53 position-0 root74

[C1049](../certificates/C1049-5901-u55-original-anchor-subset/STATEMENT.md) closes root74 from all 298 representative shards, including a complete seven-interval recovery of one stubborn target. The independently replayed whole-root vector matches exactly. Coverage becomes 1,089/1,146 (927 historical direct vectors and 162 certificate closures); [57 remain](w7d5-55-anchor-frontier.tsv). No new unrestricted bound.

## Four further original U55 anchors

[C1050](../certificates/C1050-5901-u55-original-anchor-subset/STATEMENT.md) excludes P0 position-0 root111 and position-1 roots103,110,125. All 1,142 representatives reconstruct the independent uncapped replay vectors exactly. Coverage becomes 1,093/1,146 (927 historical direct vectors and 166 certificate closures); [53 remain](w7d5-55-anchor-frontier.tsv). No new unrestricted bound.

## Nine more grouped [2,3] alternate hypotheses

[C1051](../certificates/C1051-5901-u55-group2-3-alt-subset/STATEMENT.md) closes six P0 position-0 roots (66,109,121,123,140,143), P1 position-1 roots152,172 and position-2 root152. All 1,821 representatives match independent replay exactly. The grouped [partial direct ledger](w7d5-55-group2-3-direct-partial.tsv) now holds 31 newly verified vectors, yielding 1,006 direct plus 99 nested, 1,105/1,128 total, [23 remaining](w7d5-55-group2-3-frontier.tsv). No new original closure or unrestricted bound.

## Grouped [2,3] P1 complete

[C1052](../certificates/C1052-5901-u55-special-ranks2-3-p1/STATEMENT.md) accounts for all 564 P1 alternate hypotheses: 518 independently replayed direct rows (492 historical and 26 reconstructed from 1,033 exact first-target representatives) and 46 nested exclusions in C1028/C1029/C1031. Six previously open original P1 cases with minimum profile rank 2 or 3 are excluded. U55 coverage becomes 1,099/1,146 (927 historical direct vectors and 172 certificate closures); [47 remain](w7d5-55-anchor-frontier.tsv). Grouped [2,3] effective coverage is 1,106/1,128, with [22 P0 alternatives remaining](w7d5-55-group2-3-frontier.tsv). The unrestricted range is unchanged.

## Original P0 position-0 roots110 and129

[C1053](../certificates/C1053-5901-u55-original-anchor-subset/STATEMENT.md) excludes the rank-55 root110 and rank-65 root129. All 561 representatives match independent uncapped replay exactly. Coverage becomes 1,101/1,146 (927 historical direct vectors and 174 certificate closures); [45 remain](w7d5-55-anchor-frontier.tsv). No new unrestricted bound.

## Three additional grouped [2,3] P0 alternatives

[C1054](../certificates/C1054-5901-u55-group2-3-alt-subset/STATEMENT.md) closes P0 position-0 roots149,152,167. All 864 representatives match independent replay, including one reconstructed from four exact intervals covering all kept-bank offsets. The [partial direct ledger](w7d5-55-group2-3-direct-partial.tsv) now holds 35 newly verified vectors, giving 1,010 direct plus 99 nested, 1,109/1,128 total and [19 P0 remaining](w7d5-55-group2-3-frontier.tsv). No new original closure or unrestricted bound.

## Six further grouped [2,3] P0 alternatives

[C1055](../certificates/C1055-5901-u55-group2-3-alt-subset/STATEMENT.md) closes P0 position-0 root172 and position-1 roots66,109,121,143,149. All 1,720 representatives match independent replay, including one reconstructed from five exact intervals covering all kept-bank offsets. The [partial direct ledger](w7d5-55-group2-3-direct-partial.tsv) now holds 41 newly verified vectors, giving 1,016 direct plus 99 nested, 1,115/1,128 total and [13 P0 remaining](w7d5-55-group2-3-frontier.tsv). No new original closure or unrestricted bound.

## Original P0 rank-28 position-0 root103

[C1056](../certificates/C1056-5901-u55-original-anchor-subset/STATEMENT.md) excludes root103, with all 269 representative shards matching independent uncapped replay exactly. Coverage becomes 1,102/1,146 (927 historical direct vectors and 175 certificate closures); [44 remain](w7d5-55-anchor-frontier.tsv). No new unrestricted bound.

## Rank-one alternate nested interval [44,47]

[C1057](../certificates/C1057-5901-u55-dual-rank1-44-47/STATEMENT.md) establishes the first nested exclusion for the rank-one parent alternate route. The independently audited dual census of 34 words covers all 204 exact alternatives; uncapped replay matches every vector. In the separately audited 374-word parent census, 36 previously open cases have minimum nonspecial rank in [44,47]. The prior recorded direct ledger holds 1,343 rows, [36 nested exclusions](w7d5-55-rank1-alt-closures.tsv) are now certified, and [865 parent alternatives](w7d5-55-rank1-alt-frontier.tsv) remain. No new original exclusion or unrestricted bound.

## Three further grouped [2,3] P0 alternatives

[C1058](../certificates/C1058-5901-u55-group2-3-alt-subset/STATEMENT.md) closes position-1 roots150,152,167. All 869 representative shards match independent replay, including a six-interval recovery of one target covering all kept-bank offsets. The [partial direct ledger](w7d5-55-group2-3-direct-partial.tsv) now holds 44 newly verified vectors, giving 1,019 direct plus 99 nested, 1,118/1,128 total and [10 P0 remaining](w7d5-55-group2-3-frontier.tsv). No new original closure or unrestricted bound.

## Original P0 rank-53 position-0 root112

[C1059](../certificates/C1059-5901-u55-original-anchor-subset/STATEMENT.md) excludes root112; all 271 representative shards reconstruct the independent uncapped replay vector. Coverage becomes 1,103/1,146 (927 historical direct vectors and 176 certificate closures); [43 remain](w7d5-55-anchor-frontier.tsv). No new unrestricted bound.

## Two more grouped [2,3] P0 alternatives

[C1060](../certificates/C1060-5901-u55-group2-3-alt-subset/STATEMENT.md) closes P0 position-2 roots69 and150. All 585 representatives match independent replay exactly. The [partial direct ledger](w7d5-55-group2-3-direct-partial.tsv) now holds 46 newly verified vectors, giving 1,021 direct plus 99 nested, 1,120/1,128 total and [eight P0 remaining](w7d5-55-group2-3-frontier.tsv). No new original closure or unrestricted bound.

## Direct A-anchor band reduction for minimum ranks 7–8

[C1061](../certificates/C1061-5901-u55-direct-ranks7-8-band43-50/STATEMENT.md) starts an alternative to enumerating the large third-anchor census: fix an A anchor (rank 7 or 8), require at least one B block, allow A, B or ranks greater than B's upper endpoint, and partition the minimum rank outside A into disjoint B bands. The band [43,50] has two independently audited A words; all 12 constrained pattern-position hypotheses match independent uncapped replay. The [band ledger](w7d5-55-ranks7-8-band-coverage.tsv) certifies one of 16 bands, spanning the possible minimum outside A when complete. No original-family exclusion is claimed until all bands are covered. The unrestricted interval remains 5,901–5,905.

## Original P0 rank-55 position-0 root128

[C1062](../certificates/C1062-5901-u55-original-anchor-subset/STATEMENT.md) excludes root128; all 290 representative shards reconstruct the independent uncapped replay vector. Coverage becomes 1,104/1,146 (927 historical direct vectors and 177 certificate closures); [42 remain](w7d5-55-anchor-frontier.tsv). No new unrestricted bound.

- 2026-12-31: C1063 independently excludes 864 dual alternatives at rank-one / ranks 35–42, closing 96 parent alternatives. Rank-one parent frontier: 1,343 recorded direct + 132 nested = 1,475/2,244, 769 open. Original U55 remains 1,104/1,146, 42 open; unrestricted range 5,901–5,905.

- 2026-12-31: C1064 certifies 3 more group 2–3 P0 alternates, 857 first-target representatives and independent uncapped whole-root vectors; 1,123/1,128 covered (5 P0 remaining). C1065 excludes A=[7,8], B=[601,863] with 12 exact matched vectors; 2/16 bands certified. Original U55 remains 1,104/1,146; unrestricted range 5,901–5,905.

- 2026-12-31: C1066 excludes A=[7,8], B=[401,600] with 12 exact independently matched vectors; 3/16 bands certified. Original U55 remains 1,104/1,146; unrestricted range 5,901–5,905.

- 2026-12-31: C1067 excludes A=[7,8], B=[79,98] with 12 independently matched vectors; 4/16 bands certified. C1068 certifies group 2–3 P0 position 2 root 109, 285 exact representative vectors matching the uncapped whole-root replay; 1,124/1,128 covered (4 P0 remaining). Original U55 remains 1,104/1,146; unrestricted range 5,901–5,905.

- 2026-12-31: C1069 certifies group 2–3 P0 position 2 root 149, 278 exact representative vectors matching the uncapped whole-root replay. Group coverage 1,125/1,128 (three P0 remaining). Original U55 remains 1,104/1,146; unrestricted range 5,901–5,905.

- 2026-12-31: C1070 certifies original P0 position 0 root 125 (rank 28), 285 exact representatives matching uncapped whole-root replay. Original U55 coverage 1,105/1,146; 41 remain. Unrestricted range 5,901–5,905.

- 2026-12-31: C1071 certifies group 2–3 P0 position 2 root 152, 300 exact representative vectors (including one recovered from six gap-free intervals) matching uncapped coarse-tree whole-root replay. Group coverage 1,126/1,128 (two P0 remaining). Original U55 remains 1,105/1,146; unrestricted range 5,901–5,905.

- 2026-12-31: C1072 and C1073 exclude A=[7,8], B=[18,19] and [251,400] respectively, with 12 independently matched exact vectors per band; 6/16 bands certified. Original U55 remains 1,105/1,146; unrestricted range 5,901–5,905.

- 2026-12-31: C1074 evaluates all 855 possible B ranks with each A=[7,8] profile using a four-block suffix resource recurrence. 581 ranks impossible, including 62 beyond the six already certified full bands; independent five-block required-B flag recurrence confirms all 62. Scoped exclusions only; original U55 remains 1,105/1,146, unrestricted range 5,901–5,905.

- 2026-12-31: C1075 certifies group 2–3 P0 position 1 root 172, 300 exact representatives (including one recovered from nine gap-free offsets) matching uncapped whole-root replay. Group coverage 1,127/1,128 (only P0 position 2 root 172 remains). Original U55 remains 1,105/1,146; unrestricted range 5,901–5,905.

- 2026-12-31: C1076 completes the P0 grouped rank-2–3 family: 483 historical direct + 28 fully reconstructed exact roots (8,056 representatives, including 35 gap-free intervals recovering six representatives) + 53 nested = 564/564. Together with C1052 (P1), all 1,128/1,128 grouped alternate hypotheses are excluded, with no overlaps. Six original P0 hypotheses now close, giving 1,111/1,146 original U55 cases covered, 35 remain. Unrestricted range 5,901–5,905. All claims scoped to this U55 family.

- 2026-12-31: C1077 excludes original P0 position 2 roots 42 and 73 (rank 65), 553 exact representatives matching independent uncapped coarse-tree whole-root vectors. Original U55 coverage 1,113/1,146; 33 remain. Unrestricted range 5,901–5,905.

- 2026-12-31: C1078 certifies eight direct required-B resource modes, 114 vectors matching the independent oracle exactly. Rank-7/8 cumulative B coverage gains five singleton ranks (30,40,42,56,59), with six original bands still fully certified and 62 additional resource-only ranks from C1074. Three higher-rank partial modes also excluded. Original U55 remains 1,113/1,146; unrestricted interval 5,901–5,905.

- 2026-12-31: C1079 certifies fourteen direct rank-one B modes with 84 exact vectors matching the independent resource oracle, closing 229 additional rank-one parent alternatives. Recorded coverage 1,343 direct +361 nested =1,704/2,244, 540 remain. Original U55 remains 1,113/1,146; unrestricted range 5,901–5,905.

- 2026-12-31: C1080 closes 96 rank-one parent alternatives by seven direct singleton B bands, 42 independently matched vectors. Recorded direct 1,343 + nested457=1,800/2,244 (444 remain). C1081 closes original P0 position 1 root112 (rank53), 300 exact representatives, one from eight exact kept-bank intervals; complete vector matches independent replay. Original U55 coverage 1,114/1,146, 32 remain. Unrestricted range 5,901–5,905.

- 2026-12-31: C1082 certifies three original P0 position 1 roots72,128,129 (ranks55,55,65), 863 exact reps and independent uncapped whole-root vectors. Four reps recovered from 32 gap-free intervals. Original U55 coverage 1,117/1,146, 29 remain; unrestricted range 5,901–5,905.

- 2026-12-31: C1083 combines exact pair geometry and resource ranks to exclude B147 and B161 in the A=[7,8] direct family. Both independent relative mask relabeling and literal traversal agree on all 36 pair counts; all 18 B words lack compatible-A resource completions, without a full path search. Two additional scoped B ranks, original U55 remains 1,117/1,146, unrestricted range 5,901–5,905.

- 2026-12-31: C1084 excludes fourteen required B ranks (twelve beyond C1083) in A=[7,8] by exact feasible A multiplicity counts and disjoint set packing, ignoring bridge constraints. All 180 B words rejected; independent literal-mask fixed-order packing matches all statuses and placement counts, and independent resource DP verifies all count pairs. No original count or unrestricted bound change: U55 1,117/1,146, range 5,901–5,905.

- 2026-12-31: C1085 certifies original rank53 P0 position2 root43, 271 representative vectors exact including two from 16 gap-free intervals covering 12,032,266 slots, independent whole-root replay matches. Original U55 coverage 1,118/1,146, 28 remain. Unrestricted range 5,901–5,905.

- 2026-12-31: C1086 certifies original rank55 P0 position2 root110, 298 exact representative vectors matching independent whole-root replay. Original U55 coverage 1,119/1,146, 27 remain. Unrestricted range 5,901–5,905.

- 2026-12-31: C1087 certifies original P0 position2 roots125 (rank28),129 (rank65), 564 exact representative vectors matching independent uncapped whole-root replays. All original rank65 hypotheses are now excluded. Original U55 1,121/1,146, 25 remain. C1088 excludes 14 further required B ranks for A=[7,8] via full six-mask packing, independent literal/checker and exact resource case audit; all 208 B words rejected, 117 resource cases, no cap. Scoped results only. Unrestricted interval 5,901–5,905.

- 2026-12-31: C1089 excludes five further A=[7,8] B ranks135,154,157,162,213 by full six-block packing, allowing either 3 or 4 A blocks. Independent resource/case audit includes all 27 cases, literal and ordered replay confirms all 57 B words excluded. C1090 certifies original P0 position1 root43, 271 reps exact and uncapped whole-root match. Three reps recovered from 25 exact offset intervals. Original U55 1,122/1,146, 24 remain. Unrestricted range 5,901–5,905.

- 2026-12-31: C1091 certifies B176,237,247 with memory-bounded streamed pair compatibility and complete six-mask packing. All 58 B words and 58 resource tuples audited; independent literal-stream checker confirms pair counts and exclusion statuses. No original closure or unrestricted bound change: 1,122/1,146, range 5,901–5,905.

- 2026-12-31: C1092 certifies eight direct rank-one modes (14,23,4,5,71,74,75,77), 48 independently matched exact vectors, closing 132 parent alternates. Recorded direct1,343 + nested589=1,932/2,244, 312 open. Original U55 remains 1,122/1,146, global interval 5,901–5,905.

- 2026-12-31: C1093 excludes three more A7–8 B ranks139,142,197 using streamed three-outside-A packing, all 83 resource cases and 32 words independently checked. Original U55 remains1,122/1,146; unrestricted interval 5,901–5,905.

- 2026-12-31: C1094 excludes fifteen further A7–8 B ranks141,156,173,188,189,190,195,196,214,231,234,235,236,245,246. All 1,310 resource tuples and 256 B words audited independently; literal-stream replay matches all exclusion statuses and pair counts. Original U55 remains1,122/1,146, global range5,901–5,905.

- 2026-12-31: C1095 uses generic multitype disjoint packing to exclude seven further A7–8 required B ranks72,73,78,115,150,151,168. Complete 396 resource tuples and 50 B words, independent literal-stream replay exact with no caps credited. Original U55 remains 1,122/1,146; unrestricted range5,901–5,905.

- 2026-12-31: C1096 excludes B130 in A7–8 U55 through hole-aware disjoint exact-cover branching. All eight B words, 61 resource tuples audited; literal replay with alternate pivot matches all exclusions. No cap credited. Original U55 remains 1,122/1,146; unrestricted range 5,901–5,905.

- 2026-12-31: C1097 excludes required B29,32,33,35,37,39,41,54,101,102,104,105 in A7–8 through 144 independently matched direct-anchor vectors. Original U55 unchanged at 1,122/1,146; unrestricted range 5,901–5,905.

- 2026-12-31: C1098 closes P0 position1 root74 and P0 position2 roots112,128. All 876 representatives match three uncapped whole-root vectors; 7 representative shards reconstructed from 59 exact intervals covering 42,112,931 offsets. Original U55 now 1,125/1,146, 21 remain; unrestricted range 5,901–5,905.

- 2026-12-31: C1099 closes 26 original rank-one parent alternates via matched fast and independent top-down resource-oracle whole-root vectors. Parent coverage 1,343 direct +615 certificate closures =1,958/2,244, 286 open. C1100 independently excludes A7–8 B120,128,152,163 by hole-aware exact cover: 321 exact resource tuples,35 B words. Original U55 unchanged at 1,125/1,146, unrestricted range 5,901–5,905.

- 2026-12-31: C1101 closes P0 position2 roots72,103 with 575 exact representative shards and two matching uncapped whole-root vectors. 48 intervals recover six shards covering 36,096,798 offsets. Original U55 now 1,127/1,146, 19 remain. C1102 excludes B108,113,118,131 even when only one A block is present; all 1,369 resource tuples and 26 B words independently audited. Global range 5,901–5,905.

- 2026-12-31: C1103 closes 21 additional rank-one parent alternatives, 1,343 historic direct +636 certificate closures =1,979/2,244, 265 remain. C1104 excludes A7–8 B165,182,183 by hole-aware exact cover, 272 resource tuples and 40 B words independently audited. Original U55 remains1,127/1,146, unrestricted range5,901–5,905.

- 2026-12-31: C1105 excludes rank-one B63 and B76, 12 independently matched vectors, closing 32 previously open parent alternatives; parent 1,343 direct +668 certificate closures =2,011/2,244, 233 remain. C1106 excludes A7–8 B109 through 12 exact direct-anchor vectors. Original U55 remains1,127/1,146; global range5,901–5,905.

- 2026-12-31: C1107 excludes four further A7–8 B134,137,138,140 (2,073 resource tuples,32 B words). C1108 excludes B114,117,119 with general single-A packing (2,090 resource tuples,18 B words). Both independent geometry replay and resource audit matched, no caps. Original U55 remains 1,127/1,146, range5,901–5,905.

- 2026-12-31: C1109 closes 11 rank-one parent alternatives via independent matched whole-root vectors. 1,343 historic direct +679 certificate closures =2,022/2,244, 222 remain. Original U55 1,127/1,146, global interval5,901–5,905.

- 2026-12-31: C1110 excludes required B169,170,181,184,186 in A7–8 through 1,507 resource tuples and 65 exact B-word exclusions. Independent pair census and literal replay match. Together with the preceding certificates, all required-B modes with minimum A multiplicity at least two are excluded. Original U55 remains1,127/1,146; global range5,901–5,905.

- 2026-12-31: C1111 closes 14 rank-one parent alternatives via independent matched whole-root vectors. 1,343 historic direct +693 certificate closures =2,036/2,244, 208 remain. Original U55 1,127/1,146, global interval5,901–5,905.

- 2026-12-31: C1112 and C1113 exclude A7–8 required B9 and B11 by re-anchoring at the minimum non-A block rather than choosing A. Full 30,015-word grouped census independently regenerated; all 12 exact normalized hypotheses match fast and top-down resource oracle. 810/855 required B modes excluded;45 remain. Original U55 1,127/1,146; unrestricted range5,901–5,905.

- 2026-12-31: C1114 excludes A7–8 B10 via complete re-anchored census and six exact matched vectors (811/855 required modes,44 remain). C1115 closes final original high-rank anchor P0 position2 root74; 298 representatives, four from34 intervals covering24,064,532 offsets, exactly match uncapped whole-root replay. Original U55 now1,128/1,146, only six rank1 and twelve rank7/8 original hypotheses remain. C1116 closes five more rank-one parent alternatives,1,343 direct+698 certificate closures=2,041/2,244,203 remain. Unrestricted range5,901–5,905.

- 2026-12-31: C1117 closes seven additional rank-one parent alternatives via independent matched whole-root vectors. 1,343 historic direct+705 certificate closures=2,048/2,244,196 remain. Original U55 remains1,128/1,146; global interval5,901–5,905.

- 2026-12-31: C1118 excludes A7–8 B15,16 via24 exact independently matched parent vectors; C1120 excludes B20 via12 vectors. 814/855 required modes excluded,41 remain. C1119 excludes seven more rank1 parent anchors; rank1 B9,10,31 fully covered, parent 1,343 historic direct+712 certificate closures=2,055/2,244,189 remain. Original U55 unchanged1,128/1,146, unrestricted range5,901–5,905.

- 2026-12-31: C1121 excludes A7–8 required B21 and22 via24 exact grouped-parent hypotheses and independent oracle. 816/855 required B modes excluded,39 remain. Original U55 remains1,128/1,146; unrestricted range5,901–5,905.

- 2026-12-31: C1122 excludes nine rank1 parent alternatives, including final rank34 alternatives. 1,343 direct+721 certificate closures=2,064/2,244,180 remain. C1123 excludes A7–8 B26 via12 exact matched vectors,817/855 required ranks excluded,38 remain. Original U55 unchanged1,128/1,146, unrestricted range5,901–5,905.

- 2026-12-31: C1124 excludes required B23 (12 exact grouped-parent vectors); C1125 excludes B36,64,66,67,77 via108 independently matched vectors. A7–8 required modes now823/855 excluded,32 remain. Original U55 unchanged1,128/1,146; global interval5,901–5,905.

- 2026-12-31: C1126 closes eight more rank-one parent alternatives via independent whole-root replay, including the last required-rank25 alternatives. 1,343 historic direct+729 certificate closures=2,072/2,244,172 remain. Original U55 unchanged1,128/1,146; unrestricted range5,901–5,905.

- 2026-12-31: C1127 excludes A7–8 required B31,34,38,71,75 via84 exact grouped-parent hypotheses and independent resource oracle. 828/855 modes excluded,27 remain. Original U55 remains1,128/1,146; unrestricted range5,901–5,905.

- 2026-12-31: C1128 closes six more rank-one parent alternatives, including the last B27 and B58 hypotheses; 1,343 historic direct+735 certificate closures=2,078/2,244,166 remain. Original U55 unchanged1,128/1,146, unrestricted range5,901–5,905.

- 2026-12-31: C1129 excludes nine rank1 parent alternatives,1,343 direct+744 certificate closures=2,087/2,244,157 remain. C1130 excludes A7–8 required B60,74,76 via72 exact independently matched vectors,831/855 modes excluded,24 remain. Original U55 unchanged1,128/1,146; global range5,901–5,905.

- 2026-12-31: C1131 closes the entire rank1 required-B13 branch by independent dual-interval re-anchoring. All456 exact third-anchor vectors match;12 formerly open rank-one parent alternatives excluded. 1,343 historic direct+756 certificate closures=2,099/2,244,145 remain. Original U55 remains1,128/1,146; unrestricted range5,901–5,905.

- 2026-12-31: C1132 excludes A7–8 B14 by complete dual-interval third-anchor re-anchoring. All654 exact normalized hypotheses across109 words independently match. 832/855 required ranks excluded,23 remain. Original U55 remains1,128/1,146; global range5,901–5,905.

- 2026-12-31: C1133 excludes A7–8 B111 and116 through72 exact grouped-parent hypotheses and independent oracle. 834/855 modes excluded,21 remain. Original U55 remains1,128/1,146; unrestricted range5,901–5,905.

- 2026-12-31: C1134 and C1135 exclude complete rank1 B3 and B51 through dual-interval re-anchoring,636 and564 exact hypotheses respectively;24 parent alternatives closed. Rank1 parent now1,343 direct+780 certificate closures=2,123/2,244,121 remain. C1136 excludes A7–8 B125 via42 exact matched parent vectors,835/855 modes excluded,20 remain. Original U55 unchanged1,128/1,146; global range5,901–5,905.

- 2026-12-31: C1137 excludes rank-one B12 via 786 exact dual-interval third-anchor hypotheses. The independently audited parent census closes 12 alternatives, bringing rank-one parent coverage to 1,343 direct + 792 certificate closures = 2,135/2,244, 109 remain. Original U55 unchanged 1,128/1,146; unrestricted range 5,901–5,905.

- 2026-12-31: C1138 excludes A7–8 B13 via 1,488 exact third-anchor hypotheses and independent resource oracle. 836/855 required B modes excluded, 19 remain. Original U55 remains 1,128/1,146; unrestricted range 5,901–5,905.

- 2026-12-31: C1139 excludes rank-one B52 through 798 exact dual-interval hypotheses and independent oracle. A further 18 parent alternatives are closed, bringing rank-one parent coverage to 1,343 direct + 810 certificate closures = 2,153/2,244; 91 remain. Original U55 remains 1,128/1,146; unrestricted range 5,901–5,905.

- 2026-12-31: C1140 excludes rank-one B2 through all 1,134 exact dual-interval hypotheses and independent oracle. Fifteen capped fast rows were recovered by uncapped retries before credit. Six parent alternatives close, bringing rank-one parent coverage to 1,343 direct + 816 certificate closures = 2,159/2,244; 85 remain. Original U55 remains 1,128/1,146; unrestricted range 5,901–5,905.

- 2026-12-31: C1141 excludes two rank-one parent alternatives by matched exact whole-root vectors with independent zero-block resource checks. Rank-one parent coverage 1,343 direct + 818 certificate closures = 2,161/2,244; 83 remain. Original U55 unchanged at 1,128/1,146, unrestricted range 5,901–5,905.

- 2026-12-31: C1142 excludes two additional rank-one parent alternatives through exact whole-root vectors and independent zero-block resource verification, bringing parent coverage to 1,343 direct + 820 certificate closures = 2,163/2,244; 81 remain. Original U55 unchanged 1,128/1,146; unrestricted range 5,901–5,905.

- 2026-12-31: C1143 excludes rank-one B53 through all 1,524 exact dual-interval hypotheses and independent oracle. Sixteen capped fast rows were recovered by uncapped retries before credit. Eighteen parent alternatives close, bringing rank-one parent coverage to 1,343 direct + 838 certificate closures = 2,181/2,244; 63 remain. Original U55 remains 1,128/1,146; unrestricted range 5,901–5,905.

- 2026-12-31: C1144 excludes two additional rank-one B28 parent alternatives through exact whole-root vectors and independent zero-block resource feasibility. Rank-one parent coverage 1,343 direct + 840 certificate closures = 2,183/2,244; 61 remain. Original U55 unchanged 1,128/1,146; unrestricted range 5,901–5,905.

- 2026-12-31: C1145 excludes A7–8 required B12 through 3,618 exact third-anchor hypotheses and independent oracle. All 24 capped fast rows recovered uncapped before credit. A7–8 required modes 837/855 excluded, 18 remain. Original U55 remains 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1146 excludes rank-one B17 through all 1,350 exact dual-interval hypotheses and independent oracle. Twenty-four capped fast rows recovered uncapped; resumed oracle ledger independently reconciled. Twelve parent alternatives close, bringing rank-one parent coverage to 1,343 direct + 852 certificate closures = 2,195/2,244; 49 remain. Original U55 remains 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1147 independently excludes the final three rank-one B28 parent alternatives and one B55 alternative. Rank-one parent coverage 1,343 direct + 856 certificate closures = 2,199/2,244; 45 remain. Original U55 unchanged at 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1148 excludes all rank-one required B65 via 6,264 exact independently matched dual-interval third-anchor hypotheses. Nineteen rank-one parent alternatives close, bringing parent coverage to 1,343 direct + 875 certificate closures = 2,218/2,244; 26 remain. Original U55 remains 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1149 excludes A7–8 B58 through 18 exact grouped-parent hypotheses and independent top-down resource oracle. A7–8 required modes 838/855 excluded, 17 remain. Original U55 remains 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1150 excludes A7–8 B126 through all 42 exact grouped-parent hypotheses and independent oracle. All ten previously incomplete fast hypotheses recovered. A7–8 required modes 839/855 excluded, 16 remain. Original U55 remains 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1151 excludes four further rank-one B55 parent alternatives with independent exact resource-oracle checks. Rank-one parent coverage 1,343 direct + 879 certificate closures = 2,222/2,244; 22 remain. Original U55 unchanged 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1152 excludes A7–8 B57 through 18 exact grouped-parent hypotheses and independent top-down resource oracle. All interrupted oracle rows recovered and reconciled before credit. A7–8 required modes 840/855 excluded, 15 remain. Original U55 remains 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1153 excludes four further rank-one B55 parent alternatives with independent exact resource-oracle checks. Rank-one parent coverage 1,343 direct + 883 certificate closures = 2,226/2,244; 18 remain. Original U55 unchanged 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1154 excludes A7–8 required B25 through all 7,080 matched exact third-anchor hypotheses and independent resource oracle. A7–8 required modes 841/855 excluded, 14 remain. Original U55 remains 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1155 excludes three further rank-one B55 parent alternatives by independent exact resource-oracle checks. Rank-one parent coverage 1,343 direct + 886 certificate closures = 2,229/2,244; 15 remain. Original U55 unchanged 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1156 excludes the final three rank-one B55 parent alternatives with exact independent resource-oracle checks. Rank-one parent coverage 1,343 direct + 889 certificate closures = 2,232/2,244; only B7 and B8 remain, six each. Original U55 unchanged 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1157 excludes A7–8 required B99 through all 10,092 independently matched exact third-anchor hypotheses. A7–8 required modes 842/855 excluded, 13 remain. Original U55 unchanged 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1158 excludes A7–8 required B51 through all 4,416 independently matched exact third-anchor hypotheses, including 16 previously capped fast rows recovered uncapped. A7–8 required modes 843/855 excluded, 12 remain. Original U55 unchanged 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1159 excludes A7–8 required B136 and B153 with all 108 independently matched grouped-parent vectors. A7–8 required modes 845/855 excluded, 10 remain. Original U55 unchanged 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1160 excludes third-profile rank 13 within rank-one required B8 through a 60-word triple-interval fourth-anchor census and all 360 exact independently matched hypotheses. This is a nested B8 subfamily, not a complete B8 closure. Rank-one parent remains 2,232/2,244, A7–8 845/855, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1161 excludes third-profile rank 51 within rank-one required B8 through a 163-word triple-interval fourth-anchor census and all 978 exact independently matched hypotheses. This is a nested B8 subfamily, not a complete B8 closure. Rank-one parent remains 2,232/2,244, A7–8 845/855, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1162 excludes A7–8 required B127 with all 42 independently matched exact grouped-parent vectors. Exact original and coarse-tree replays were reconciled before credit. A7–8 required modes 846/855 excluded, 9 remain. Rank-one parent 2,232/2,244, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1163 excludes third-profile rank 12 within rank-one required B8 through a 155-word triple-interval fourth-anchor census and all 930 exact independently matched hypotheses. This is a nested B8 subfamily, not a complete B8 closure. Rank-one parent remains 2,232/2,244, A7–8 846/855, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1164 excludes third-profile rank 52 within rank-one required B8 through a 248-word triple-interval fourth-anchor census and all 1,488 exact independently matched hypotheses. This is a nested B8 subfamily, not a complete B8 closure. Rank-one parent remains 2,232/2,244, A7–8 846/855, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1165 excludes A7–8 required B52 through all 7,782 independently matched exact third-anchor hypotheses. A7–8 required modes 847/855 excluded, 8 remain. Rank-one parent 2,232/2,244, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1166 excludes third-profile rank 17 within rank-one required B8 through a 489-word triple-interval fourth-anchor census and all 2,934 exact independently matched hypotheses. This is a nested B8 subfamily, not a complete B8 closure. Rank-one parent remains 2,232/2,244, A7–8 847/855, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1167 excludes A7–8 required B100 with all 30 independently matched exact grouped-parent vectors. Previously capped whole roots were completed by literal first-target representative partitions; all missing shards recovered uncapped, and the included partition ledgers independently reconstruct the exact whole-root vectors. A7–8 required modes 848/855 excluded, 7 remain. Rank-one parent 2,232/2,244, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1168 excludes third-profile rank 53 within rank-one required B8 through a 1,011-word triple-interval fourth-anchor census and all 6,066 exact independently matched hypotheses. This is a nested B8 subfamily, not a complete B8 closure. Rank-one parent remains 2,232/2,244, A7–8 848/855, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1169 excludes third-profile rank 25 within rank-one required B8 through a 228-word triple-interval fourth-anchor census and all 1,368 exact independently matched hypotheses. This is a nested B8 subfamily, not a complete B8 closure. Rank-one parent remains 2,232/2,244, A7–8 848/855, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1170 excludes third-profile rank 27 within rank-one required B8 through a 500-word triple-interval fourth-anchor census and all 3,000 exact independently matched hypotheses. This is a nested B8 subfamily, not a complete B8 closure. Rank-one parent remains 2,232/2,244, A7–8 848/855, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1171 excludes third-profile rank 12 within rank-one required B7 through a 70-word triple-interval fourth-anchor census and all 420 exact independently matched hypotheses. This is a nested B7 subfamily, not a complete B7 closure. Rank-one parent remains 2,232/2,244, A7–8 848/855, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1172 excludes third-profile rank 51 within rank-one required B7 through an 80-word triple-interval fourth-anchor census and all 480 exact independently matched hypotheses. This is a nested B7 subfamily, not a complete B7 closure. Rank-one parent remains 2,232/2,244, A7–8 848/855, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1173 excludes third-profile rank 51 within A7–8 required B17 through a 112-word triple-interval fourth-anchor census and all 672 exact independently matched hypotheses. This is a nested B17 subfamily, not a complete B17 closure. Rank-one parent remains 2,232/2,244, A7–8 848/855, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1174 excludes third-profile rank 52 within rank-one required B7 through a 125-word triple-interval fourth-anchor census and all 750 exact independently matched hypotheses. This is a nested B7 subfamily, not a complete B7 closure. Rank-one parent remains 2,232/2,244, A7–8 848/855, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1175 excludes third-profile rank 52 within A7–8 required B17 through a 196-word triple-interval fourth-anchor census and all 1,176 exact independently matched hypotheses. This is a nested B17 subfamily, not a complete B17 closure. Rank-one parent remains 2,232/2,244, A7–8 848/855, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1177 excludes third-profile rank 63 within rank-one required B8 through a 515-word triple-interval fourth-anchor census and all 3,090 exact independently matched hypotheses. This is a nested B8 subfamily, not a complete B8 closure. Rank-one parent remains 2,232/2,244, A7–8 848/855, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1178 excludes third-profile rank 27 within rank-one required B7 through a 178-word triple-interval fourth-anchor census and all 1,068 exact independently matched hypotheses. This is a nested B7 subfamily, not a complete B7 closure. Rank-one parent remains 2,232/2,244, A7–8 848/855, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1180 excludes third-profile rank 27 within A7–8 required B17 through a 325-word triple-interval fourth-anchor census and all 1,950 exact independently matched hypotheses. This is a nested B17 subfamily, not a complete B17 closure. Rank-one parent remains 2,232/2,244, A7–8 848/855, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1179 excludes third-profile rank 10 within rank-one required B7 through a 182-word triple-interval fourth-anchor census and all 1,092 exact independently matched hypotheses. This is a nested B7 subfamily, not a complete B7 closure. Rank-one parent remains 2,232/2,244, A7–8 848/855, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1181 excludes third-profile rank 10 within rank-one required B8 through a 504-word triple-interval fourth-anchor census and all 3,024 exact independently matched hypotheses. This is a nested B8 subfamily, not a complete B8 closure. Rank-one parent remains 2,232/2,244, A7–8 848/855, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1182 records the earlier 02:04 UTC B7 combined frontier snapshot: 3,100 exact paired direct vectors plus 60 disjoint manifest-pinned nested exclusions, 3,160 of 3,240 covered, 80 explicitly open. C1179 is a subsequent separate nested exclusion; this checkpoint is not a claim about the latest open count, a B-rank closure, original-family closure, or unrestricted lower bound. The smoke verifier regenerated the ordered census and audited the exact complement. Original U55 1,128/1,146, rank-one parent 2,232/2,244, A7–8 848/855; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1184 excludes third-profile rank 63 within A7–8 required B17 through a 366-word triple-interval fourth-anchor census and all 2,196 exact independently matched hypotheses. This is a nested B17 subfamily, not a complete B17 closure. Rank-one parent remains 2,232/2,244, A7–8 848/855, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1185 excludes third-profile rank 18 within rank-one required B8 through a 56-word triple-interval fourth-anchor census and all 336 exact independently matched hypotheses. The smoke verifier successfully used equivalent grouped root eligibility and an independent rebuilt line-offset index; the original two-pass Python auditor remains available with oracle replay. This is a nested B8 subfamily, not a complete B8 closure. Rank-one parent remains 2,232/2,244, A7–8 848/855, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1183 records the earlier 02:04 UTC A7–8 B17 combined frontier snapshot: 15,238 exact paired direct vectors plus 36 disjoint manifest-pinned nested exclusions, 15,274 of 15,354 covered, 80 explicitly open. C1180 and C1184 are subsequent separate nested exclusions; this checkpoint is not a claim about the latest open count, a B-rank closure, original-family closure, or unrestricted lower bound. The smoke verifier regenerated the ordered census and audited the exact complement. Original U55 1,128/1,146, rank-one parent 2,232/2,244, A7–8 848/855; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1186 and C1187 exclude third-profile rank 17 within rank-one B7 (214 words, 1,284 exact paired hypotheses) and third-profile rank 9 within rank-one B8 (128 words, 768 exact paired hypotheses). Both grouped ordered and independent indexed census verifiers passed. These are nested subfamilies, not complete B7/B8 closures. Rank-one parent remains 2,232/2,244, A7–8 848/855, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1189 excludes third-profile rank 99 within rank-one required B8 through a 216-word triple-interval fourth-anchor census and all 1,296 exact independently matched hypotheses. Grouped ordered and independent indexed census verifiers passed. This is a nested B8 subfamily, not a complete B8 closure. Rank-one parent remains 2,232/2,244, A7–8 848/855, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1188 excludes third-profile rank 53 within A7–8 required B17 through a 722-word triple-interval fourth-anchor census and all 4,332 exact independently matched hypotheses. Grouped ordered and independent indexed census verifiers passed. This is a nested B17 subfamily, not a complete B17 closure. Rank-one parent remains 2,232/2,244, A7–8 848/855, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1190 excludes third-profile rank 53 within rank-one required B7 through a 290-word triple-interval fourth-anchor census and all 1,740 exact independently matched hypotheses. Grouped ordered and independent indexed census verifiers passed. This is a nested B7 subfamily, not a complete B7 closure. Rank-one parent remains 2,232/2,244, A7–8 848/855, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1191 excludes third-profile rank 63 within rank-one required B7 through a 184-word triple-interval fourth-anchor census and all 1,104 exact independently matched hypotheses. Batched search reused the validated immutable bank and independently regenerated the ordered census for each interval; the grouped and indexed smoke verifier passed. This is a nested B7 subfamily, not a complete B7 closure. Rank-one parent remains 2,232/2,244, A7–8 848/855, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1192 excludes third-profile rank 126 within rank-one required B8 through a 1,771-word triple-interval fourth-anchor census and all 10,626 exact independently matched hypotheses. Grouped ordered and independent indexed census verifiers passed. This is a nested B8 subfamily, not a complete B8 closure. Rank-one parent remains 2,232/2,244, A7–8 848/855, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1193 excludes third-profile rank 65 within A7–8 required B17 through a 2,249-word triple-interval fourth-anchor census and all 13,494 exact independently matched hypotheses. Grouped ordered and independent indexed census verifiers passed. This is a nested B17 subfamily, not the parent B65 band or a complete B17 closure. Rank-one parent remains 2,232/2,244, A7–8 848/855, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1194 excludes third-profile rank 65 within rank-one required B7 through a 743-word triple-interval fourth-anchor census and all 4,458 exact independently matched hypotheses. Grouped ordered and independent indexed census verifiers passed, including a census-only relative-join count. This is a nested B7 subfamily, not the parent B65 band or a complete B7 closure. Rank-one parent remains 2,232/2,244, A7–8 848/855, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1176 excludes the complete A7–8 required B65 band with all 24 independently matched exact grouped-parent vectors. Each implementation independently audited all 3,933 literal first-target representatives; the previously stalled shards were resolved by 186 fast and 144 oracle gap-free adaptive offset intervals, with 19 and 11 complete representative covers respectively. The smoke verifier independently reconstructed all root vectors and both adaptive interval covers. A7–8 required modes 849/855 excluded, 6 remain (17, 27, 28, 53, 55, 63). Rank-one parent 2,232/2,244, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1195 excludes the complete A7–8 required B17 mode. Of 15,354 ordered normalized hypotheses, 15,240 have exact paired direct vectors and 114 are excluded by independently verified, manifest-pinned triple-interval certificates. The disjoint complement is empty; the recovered direct partitions independently reconstruct their ledger vectors. A7–8 required modes 850/855 excluded, 5 remain (27, 28, 53, 55, 63). Rank-one parent 2,232/2,244, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1196 and C1197 exclude rank-one B7 third-profile ranks 13 and 8 by 156 and 8,892 exact independently matched hypotheses, respectively. The ordered and independent indexed census verifiers passed for both. These are nested B7 subfamilies, not a complete B7 closure. A7–8 required modes remain 850/855, rank-one parent 2,232/2,244, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1199 excludes the complete A7–8 required B27 band with all 12 independently matched exact grouped-parent vectors. Each implementation independently audited all 1,890 literal first-target representatives; 41 fast and 46 oracle gap-free intervals complete 17 and 18 stubborn representatives respectively. A7–8 required modes 851/855 excluded, four remain (28, 53, 55, 63). Rank-one parent 2,232/2,244, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1198 excludes the complete rank-one B7 mode. All 3,240 hypotheses are covered by 3,078 paired exact direct vectors and 162 manifest-pinned nested exclusions. The standalone verifier independently verified the ordered dual and parent censuses, disjoint coverage, all six parent closures, and 34 fast/36 oracle recovered literal root partitions. Rank-one parent now 2,238/2,244 with six remaining (B8); A7–8 851/855, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1201 excludes the complete rank-one B8 mode. All 19,374 hypotheses are covered by 19,140 independently matched exact direct vectors and 234 manifest-pinned nested exclusions. Standalone smoke independently verified the ordered dual and parent censuses, disjoint coverage, all six parent closures, and 111 fast/96 oracle literal root partitions. Rank-one parent now 2,244/2,244 (1,343 historical direct and 901 certificate-closed); consolidation with the original zero-profile reduction is pending. A7–8 851/855, original U55 1,128/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1205 completes the rank-one original U55 exclusion: independently reconstructed positive and minimum-anchor censuses, byte-identical 1,343 historical direct vectors from the independent top-down oracle, plus all 901 exact dependency closures. All six original zero-profile hypotheses close. Original U55 now 1,134/1,146; only twelve rank-7/8 originals remain. A7–8 required modes 851/855, four remain (28, 53, 55, 63). Unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1200 excludes the complete A7–8 required B28 band with all 12 independently matched exact grouped-parent vectors. Each implementation independently audited all 1,869 literal first-target representatives; 161 fast and 164 oracle gap-free exact intervals recover 53/49 stubborn representatives respectively. A7–8 required modes 852/855 excluded, three remain (53,55,63). Original U55 remains 1,134/1,146; unrestricted range 5,901–5,905.

- 2027-01-01 UTC: C1250 completes the independent replay of all 927 historical direct U55 hypotheses, with byte-identical depth vectors and zero terminals. Original coverage is unchanged at 1,134/1,146; only 12 rank-7/8 hypotheses remain, equivalent to three required modes. Overall range 5,901–5,905.

- 2027-01-01 UTC: C1253 independently excludes 22 high-multiplicity rank tuples among B53/B55/B63, covering 71 B-word/rank cases (all selected with four singleton blocks and at most 200 B/C word assignments). The three whole required modes and twelve original keys remain open. Original coverage unchanged at 1,134/1,146.

- 2027-01-01 UTC: C1255 independently excludes ten additional four-singleton rank tuples among B53/B55/B63, covering 32 B-word/rank cases (>200 and <=1,500 B/C word assignments). Combined with C1253, 32 of 47 four-singleton rank tuples are now excluded. The three whole required modes and twelve original keys remain open. Original coverage unchanged at 1,134/1,146.

- 2027-01-01 UTC: C1257 independently excludes eight additional four-singleton rank tuples among B53/B55/B63, covering 26 B-word/rank cases (>1,500 and <=4,500 B/C word assignments). Combined with C1253 and C1255, 40 of 47 four-singleton rank tuples are now excluded. The three whole required modes and twelve original keys remain open. Original coverage unchanged at 1,134/1,146.

- 2027-01-01 UTC: C1258 independently excludes the final seven four-singleton rank tuples among B53/B55/B63 (21 B-word/rank cases, >4,500 B/C assignments). C1253/55/57/58 now exclude all 47/47 four-singleton tuples. Lower multiplicities still open, three overall modes and twelve original keys remain; coverage unchanged 1,134/1,146.

- 2027-01-01 UTC: C1264 closes the full B63 required outside rank mode of A7–8. All 4,005 first-target shard representatives independently matched exactly; their literal geometry weights reconstruct 24/24 normalized root hypotheses with zero terminal visits. Required modes now 853/855 excluded; B53 and B55 remain. Original coverage unchanged at 1,134/1,146; overall range 5,901–5,905.

- 2027-01-01 UTC: C1265 independently excludes 735 three-singleton rank tuples among B53/B55/B63 at cost <=1,000 B/C/D assignments per tuple, covering all 2,396 selected B-word/rank cases. B63 is included as a control after C1264. B53/B55 still open and original coverage unchanged at 1,134/1,146.

- 2027-01-01 UTC: [C1277](../certificates/C1277-5901-u55-a78-two-singleton-triple-packing/STATEMENT.md) excludes 40 selected two-singleton resource tuples across B53/B55 by exact five-block packing, ignoring the original outside anchor. No new original or entire-mode closure.

- 2027-01-01 UTC: [C1278](../certificates/C1278-5901-u55-a78-two-singleton-next-triples/STATEMENT.md) independently excludes 100 additional two-singleton resource tuples (344 word/rank checks) across B53/B55, ignoring the original outside anchor. No original or entire-mode closure.

- 2027-01-01 UTC: [C1280](../certificates/C1280-5901-u55-a78-two-singleton-200-triples/STATEMENT.md) excludes 200 further two-singleton resource tuples (703 word/rank checks) across B53/B55 by exact five-block packing, ignoring the original outside anchor. No original or entire-mode closure.

- 2027-01-01 UTC: [C1281](../certificates/C1281-5901-u55-one-singleton-four-outside-packing/STATEMENT.md) independently excludes 62 selected one-singleton resource tuples across B53/B55, ignoring the original outside anchor (186 exact word/rank checks). Two unknown tuples are uncredited. No original or entire-mode closure.

- 2027-01-01 UTC: [C1282](../certificates/C1282-5901-u55-a78-two-singleton-further-200/STATEMENT.md) independently excludes 200 additional two-singleton resource tuples across B53/B55 (714 word/rank checks). No original or entire-mode closure.

- 2027-01-01 UTC: [C1289](../certificates/C1289-5901-u55-one-singleton-middle-100/STATEMENT.md) independently excludes 100 further one-singleton resource tuples across B53/B55 (306 exact word/rank checks). No original or entire-mode closure.

- 2027-01-01 UTC: [C1285](../certificates/C1285-5901-u55-a78-two-singleton-cheap-final/STATEMENT.md) independently excludes 181 further two-singleton resource tuples across B53/B55 (661 exact word/rank checks). No original or entire-mode closure.

- 2027-01-01 UTC: [C1292](../certificates/C1292-5901-u55-word-rank-pair-incompatibility/STATEMENT.md) independently excludes 39 profile-rank pairs by exact relative mask placement, regardless of all other ranks. Every rank tuple containing an excluded pair is impossible. A separate local resource-ledger census removes 323 previously unresolved tuples across B53/B55 after C1285 and C1289; the certificate's standalone verifier proves the pair incompatibility itself, not a complete original-mode closure.

- 2027-01-01 UTC: [C1290](../certificates/C1290-5901-u55-one-singleton-further-middle-100/STATEMENT.md) independently excludes 100 further one-singleton resource tuples across B53/B55 (306 exact word/rank checks). No original or entire-mode closure.

- 2027-01-01 UTC: [C1288](../certificates/C1288-5901-u55-a78-two-singleton-middle-200/STATEMENT.md) independently excludes 200 further two-singleton resource tuples across B53/B55 (777 exact word/rank checks). No original or entire-mode closure.

- 2027-01-01 UTC: C1294 independently excludes 368 further profile-rank pairs. Against the previous 93,220 resource rank-tuple complement, this excludes 1,098 distinct tuples (924 anchored at B53, 174 at B55); C1291 then excludes 110 further distinct tuples of its 200 scoped cases after overlap. The resulting complement is 92,012 tuples (SHA-256 `bfad0537ef3ee0e18c62be816a89092672cd99cfdca758764b38f94c44f0ca34`). Original U55 remains 1,134/1,146 and required A7–8 modes 853/855; no global lower-bound change.

- 2027-01-01 UTC: [C1295](../certificates/C1295-5901-u55-rank-pair-117/STATEMENT.md) proves 117 additional rank pairs incompatible. The 400 candidates were selected by impact relative to word-pair count, and both exact traversals agree. Filtering the 92,012 remaining resource tuples from C1294/C1291 yields 8,609 additional distinct exclusions and 83,403 survivors (SHA-256 `4762c4616ad6dd7d2227c168177492ab70b97cb541304c4deb81e86f6b513970`). This is not a closure of B53/B55 or any original anchor; U55 remains 1,134/1,146, required A7–8 modes 853/855.

- 2027-01-01 UTC: [C1296](../certificates/C1296-5901-u55-rank-pair-84/STATEMENT.md) independently proves 84 additional profile-rank pairs incompatible. Applying these to the 83,403 resource tuples left by C1295 eliminates 1,213 more distinct tuples and leaves 82,190 (SHA-256 `04884ae83f8d842afe8bc3779695b37281aa8d0e3227c9c34b879ab784f1153e`). Original U55 and required-mode counts unchanged; no global lower-bound change.

- 2027-01-01 UTC: [C1297](../certificates/C1297-5901-u55-rank-pair-94/STATEMENT.md) independently proves 94 additional profile-rank pairs incompatible. Filtering the 82,190 previously unresolved resource tuples excludes another 646 distinct combinations and leaves 81,544 (SHA-256 `e89c6a83bb5c30c4f21558feb0a84802f99945051c3a1d182792bf6494287926`). No original anchor or entire required-mode closure.

- 2027-01-01 UTC: [C1298](../certificates/C1298-5901-u55-rank-pair-65/STATEMENT.md) independently excludes 65 additional rank pairs. Filtering the 81,544 remaining resource tuples excludes another 272 distinct combinations and leaves 81,272 (SHA-256 `8a44dd6c426d8828d1efc37b3629b55dd475cdca218143d97c225160f3bb7418`). No original anchor, required-mode or global lower-bound closure.

- 2027-01-01 UTC: [C1299](../certificates/C1299-5901-u55-rank-pair-47/STATEMENT.md) independently excludes 47 further rank pairs. Applying them to the previous 81,272 resource tuples excludes 123 distinct combinations and leaves 81,149 (SHA-256 `53a5183eb1e82362e2c24d405c8b3c090a6e7757d20baaaca3ad6d886a96410c`). Original and required-mode counts are unchanged.

- 2027-01-01 UTC: [C1301](../certificates/C1301-5901-u55-rank-triple-143/STATEMENT.md) independently proves 143 rank triples cannot coexist disjointly. Applying the triple filter to the 81,149 previously unresolved resource tuples excludes another 3,812 distinct combinations and leaves 77,337 (SHA-256 `ea7bd748f50f25cb326ebce65d1eb97ab3b5140ece3580a7742d49777cedb59b`). No original anchor, entire required-mode or global lower-bound closure.

- 2027-01-01 UTC: [C1304](../certificates/C1304-5901-u55-rank-quad-40/STATEMENT.md) independently proves 40 rank quadruples cannot coexist. Applying the exact quadruple filter to the 77,337 remaining resource tuples excludes another 78 distinct multisets and leaves 77,259 (SHA-256 `ad8024c32be2bbec169ffe867beeb7aae3881fd06eb78df545a95dc7edd3fa6c`). No original anchor or required-mode closure.

- 2027-01-01 UTC: [C1303](../certificates/C1303-5901-u55-rank-triple-273/STATEMENT.md) independently excludes 273 further rank triples. After C1304, applying this filter to 77,259 remaining resource tuples excludes another 2,748 distinct multisets and leaves 74,511 (SHA-256 `2a9480af23650a4fb68f83f3734114206207dcdae57def7744fa2eccbeae18eb`). No original anchor, required-mode or global lower-bound closure.

- 2027-01-01 UTC: [C1306](../certificates/C1306-5901-u55-rank-triple-220/STATEMENT.md) independently excludes 220 further rank triples. Applying this filter to the 74,511 remaining resource tuples excludes 1,365 distinct multisets and leaves 73,146 (SHA-256 `dfa42ccf233dddd9de14ac42aa93c57baabeaffc74c2909fffd62dc4046247fb`). No original anchor or required-mode closure.

- 2027-01-01 UTC: [C1309](../certificates/C1309-5901-u55-rank-quad-103/STATEMENT.md) independently excludes 103 further rank quadruples. Applying this higher-coverage filter to 73,146 remaining resource tuples excludes another 6,558 distinct multisets and leaves 66,588 (SHA-256 `ee6b4a6aec4a371d760d4cfbf76fcc79c6726e1cd414ad5c929d1cf33f7ab25e`). No original anchor or required-mode closure.

- 2027-01-01 UTC: [C1308](../certificates/C1308-5901-u55-rank-triple-224/STATEMENT.md) independently excludes 224 further rank triples. After C1309, the overlap-aware filter removes 903 distinct additional resource multisets from 66,588, leaving 65,685 (SHA-256 `c99f3a4b3658dc3617666d3f4c80516e00a5308e746a97be9753f87413ef6b0b`).

- 2027-01-01 UTC: [C1312](../certificates/C1312-5901-u55-rank-quad-97/STATEMENT.md) independently excludes 97 further rank quadruples. Removing the additional 1,982 distinct incompatible multisets leaves 63,703 (SHA-256 `8e4d5a752ac844fd86ac0256754d1ca1be2280bb10de40f04a01d4b86b288a2e`). Neither certificate closes an original anchor or required mode.

- 2027-01-01 UTC: [C1314](../certificates/C1314-5901-u55-rank-quad-128/STATEMENT.md) independently excludes 128 additional rank quadruples. Applying the filter to the 63,703 previously unresolved resource tuples excludes 4,865 more distinct multisets and leaves 58,838 (SHA-256 `1c3119f1ca8e7349e1c01abf450b99f62709fc0d91a557ae44733750ca9b59fd`). No original anchor or entire required-mode closure.

- 2027-01-01 UTC: [C1318](../certificates/C1318-5901-u55-rank-quad-142/STATEMENT.md) independently excludes 142 further rank quadruples. Applying the filter to 58,838 remaining resource multisets excludes 1,449 additional distinct combinations (1,445 in B53 and four in B55), leaving 57,389 (SHA-256 `a15152b2f2b5aed7a9a9eb28ab6af7eb982c925ffac9c6385ab78a18d3ad8194`). No original anchor or required-mode closure.

- 2027-01-01 UTC: [C1319](../certificates/C1319-5901-u55-rank-quint-79/STATEMENT.md) independently excludes 79 rank quintuples via exhaustive five-mask packing. The filter removes 355 distinct additional resource multisets from 57,389, leaving 57,034 (SHA-256 `349305c861e91ce4c82539a91990db13dcc4155f176476b534df48e95f7b421d`). No original anchor or required-mode closure.

- 2027-01-01 UTC: [C1321](../certificates/C1321-5901-u55-rank-quad-125/STATEMENT.md) independently excludes 125 additional rank quadruples. Applying the multiplicity-aware filter to the 57,034 remaining resource tuples eliminates 2,887 distinct multisets, leaving 54,147 (SHA-256 `bfe9125dbc07dfd21046e04ff2d3df5ee5d5ded4d6cf6b139bca80bc18b5d245`). No original anchor or entire required-mode closure.

- 2027-01-01 UTC: [C1327](../certificates/C1327-5901-u55-rank-quad-157/STATEMENT.md) independently excludes 157 additional rank quadruples. Removing 2,192 distinct resource multisets from the previous 54,147 leaves 51,955 (SHA-256 `6fefecf19b106395201d468a3595562636bc0a237accc005e6824b734930e2ed`). No original anchor or required-mode closure.

- 2027-01-01 UTC: [C1332](../certificates/C1332-5901-u55-six-mask-packing-500/STATEMENT.md) independently excludes 500 distinct complete six-mask resource multisets in the remaining B53/B55 modes. The verified resource residual is 51,455, SHA-256 `394ce65ca106738866aedcc3b7faf4800a031b23230a7d1be4446b9b79779b13`. Complete bank/selected word census independently verified and both exact geometry runs agree. No original required-mode or anchor closure.

- 2027-01-01 UTC: [C1333](../certificates/C1333-5901-u55-rank-quad-197/STATEMENT.md) independently excludes 197 rank quadruples. The multiplicity-aware filter removes 1,785 additional multisets after C1332, leaving 49,670 (SHA-256 `6aaad70e3471cbf83ce25c5815f2c366eedfeec24b3d13d945c63897456d1b1a`). No original anchor or required-mode closure.

- 2027-01-01 UTC: [C1339](../certificates/C1339-5901-u55-six-mask-packing-1000/STATEMENT.md) independently excludes 1,000 full six-mask packings. Accounting for overlap with the prior quadruple filter leaves 861 distinct additional exclusions and a resource frontier of 48,809 (SHA-256 `a730b059826c235947e8ddac088aa735b60d35601bdfd0093d24913e80278a4c`). No original closure.

- 2027-01-01 UTC: [C1342](../certificates/C1342-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 338 new rank quintuples. After overlap-aware filtering, 1,120 distinct additional U55 resource multisets are excluded and 47,689 remain (SHA-256 `235b0e7da3c3aeacebd10939060a6c29dbd808a4079ba3131990a1fdd63e444f`). No original closure.

- 2027-01-01 UTC: [C1344](../certificates/C1344-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 579 new rank quintuples. The overlap-aware filter removes 2,017 complete resource multisets; 45,672 remain (SHA-256 `d3f3a3c2a569f20d75f7dd384e95c50ea11c703cf217258d60667916e4b7d36c`). No original closure.

- 2027-01-01 UTC: [C1347](../certificates/C1347-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 174 additional rank quintuples, removing 480 complete resource cases after prior filters. The remaining resource frontier is 45,192 (SHA-256 `3de1073b4c753fe4dbad8f388b7e119728024e04fe65db3afb49a3149d167386`). No original closure.

- 2027-01-01 UTC: [C1351](../certificates/C1351-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 851 rank quintuples, removing 2,424 further resource multisets. The resource frontier contains 42,768 multisets (SHA-256 `07af9217853b7391c2ed8635035849a3f243c05b7e7aad5317f6f9f356217514`). No original closure.

- 2027-01-01 UTC: [C1353](../certificates/C1353-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 564 rank quintuples, removing 1,669 further resource multisets. The resource frontier contains 41,099 multisets (SHA-256 `0b7d00a277bd4eb1ce46021ada49cb9f9cfca1c53eaf32bcbcbf50fd4c102014`). No original closure.

- 2027-01-01 UTC: [C1356](../certificates/C1356-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 545 rank quintuples, removing 1,584 further resource multisets. The resource frontier contains 39,515 multisets (SHA-256 `b42c8bb87a2aca015725367cb49723e4abc636631bcb2ac6d78d712c7844d4b6`). No original closure.

- 2027-01-01 UTC: [C1359](../certificates/C1359-5901-u55-rank-six-mask-checkpoint/STATEMENT.md) independently excludes 361 distinct further full six-mask resource cases. The resource frontier contains 39,154 multisets (SHA-256 `6b70a3ed6f8e877efe44d5f0af01b880288c7d2ea38ca6ab789d06def515710b`). No original closure.

- 2027-01-01 UTC: [C1360](../certificates/C1360-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 274 rank quintuples, removing 761 further resource multisets. The resource frontier contains 38,393 multisets (SHA-256 `484dcda7de84007759d50af7c1b9f9dd54c6d0273cd66d60a942b2a2d4820842`). No original closure.

- 2027-01-01 UTC: [C1362](../certificates/C1362-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 361 rank quintuples, removing 1,047 further resource multisets. The resource frontier contains 37,346 multisets (SHA-256 `c528b603eeed4900acd6f97308796a0c47c13b87a1a2d507155d1660c9f99257`). No original closure.

- 2027-01-01 UTC: [C1366](../certificates/C1366-5901-u55-rank-six-mask-checkpoint/STATEMENT.md) independently excludes 120 distinct further full six-mask resource cases. The resource frontier contains 37,226 multisets (SHA-256 `0be2a3ce40a2418d696940278f3f2e885cd63fa4f275bb8e013df79ff381ccd9`). No original closure.

- 2027-01-01 UTC: [C1368](../certificates/C1368-5901-u55-rank-six-mask-checkpoint/STATEMENT.md) independently excludes 98 distinct further full six-mask resource cases. The resource frontier contains 37,128 multisets (SHA-256 `d24082fe6b97874398eb26bd602292301cdd8c8665f817ff267e0cc78e6c5467`). No original closure.

- 2027-01-01 UTC: [C1370](../certificates/C1370-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 238 rank quintuples, removing 657 further resource multisets. The resource frontier contains 36,471 multisets (SHA-256 `b6bb016a910575c4733f7fba7586b02375c5f0ce15727b75bbfff01e9dddcfe1`). No original closure.

- 2027-01-01 UTC: [C1374](../certificates/C1374-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 124 rank quintuples, removing 283 further resource multisets. The resource frontier contains 36,188 multisets (SHA-256 `baa9ee4ad471720f6b01fc933df22b6ff7bfd614f4acba46c0c1675f04170c69`). No original closure.

- 2027-01-01 UTC: [C1377](../certificates/C1377-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 215 rank quintuples, removing 559 further resource multisets. The resource frontier contains 35,629 multisets (SHA-256 `d20add1c126c1da299eddf1cdb0da1b067a92e32ec1ad12eef077e1e2e285fd2`). No original closure.

- 2027-01-01 UTC: [C1382](../certificates/C1382-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 128 rank quintuples, removing 278 further resource multisets. The resource frontier contains 35,351 multisets (SHA-256 `1bbcf0029458e72689f2d55a4ab34f10bd15e82d6e2da687ec25f45a78c2be4b`). No original closure.

- 2027-01-01 UTC: [C1384](../certificates/C1384-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 372 rank quintuples, removing 992 further resource multisets. The resource frontier contains 34,359 multisets (SHA-256 `632fcb1e362082fc3e2d5f1eec5a7098ff2b24a0667f24706a0ed30e555eaa37`). No original closure.

- 2027-01-01 UTC: [C1388](../certificates/C1388-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 42 rank quintuples, removing 118 further resource multisets. The resource frontier contains 34,241 multisets (SHA-256 `a5f96df8c57477af7f7916d95dedda0716a1f63ee32d9788eaef4063fc0ef8af`). No original closure.

- 2027-01-01 UTC: [C1392](../certificates/C1392-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 52 rank quintuples, removing 58 further resource multisets. The resource frontier contains 34,183 multisets (SHA-256 `a358e9317d9703fb95f706aeddff26003c290163943f96414e41e068f6ca15a6`). No original closure.

- 2027-01-01 UTC: [C1395](../certificates/C1395-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 184 rank quintuples, removing 345 further resource multisets. The resource frontier contains 33,838 multisets (SHA-256 `011b4ff4fa235905c901b32dab272ad8c260ca31b6662d73387230a44b540f57`). No original closure.

- 2027-01-01 UTC: [C1398](../certificates/C1398-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 108 rank quintuples, removing 210 further resource multisets. The resource frontier contains 33,628 multisets (SHA-256 `563b11318ecc0fd051137ff8c31cdd5965644a06d7ed2cfe1f35074b7adcc9fc`). No original closure.

- 2027-01-01 UTC: [C1400](../certificates/C1400-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 40 rank quintuples, removing 77 further resource multisets. The resource frontier contains 33,551 multisets (SHA-256 `94d8815b3831f89419d65a6d167ee56acea00b7e435fe5e59e4e553595f6822d`). No original closure.

- 2027-01-01 UTC: [C1403](../certificates/C1403-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 28 rank quintuples, removing 37 further resource multisets. The resource frontier contains 33,514 multisets (SHA-256 `cc793d7fe6bc1990840d23648a8f42434cfb71daf7f7c3ddae30c6db26bb4606`). No original closure.

- 2027-01-01 UTC: [C1408](../certificates/C1408-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 57 rank quintuples, removing 118 further resource multisets. The resource frontier contains 33,396 multisets (SHA-256 `ade7cc64cfc276296eb7eb11d2f0a86e58554e405f0dee0f044d8ef9ed488877`). No original closure.

- 2027-01-01 UTC: [C1415](../certificates/C1415-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 146 rank quintuples, removing 314 further resource multisets. The resource frontier contains 33,082 multisets (SHA-256 `1b82c759bd75abb0946cd91d6b1a37ada55c03e68143c634a11d2ec9338710f0`). No original closure.

- 2027-01-01 UTC: [C1433](../certificates/C1433-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 19 further rank quintuples, removing 22 complete resource multisets. Residual 33,060 (SHA-256 `76163f1e025cd21b8a05913cad4bd09360bfecd1937c3e177cd197b1ca1c630a`). No original closure.

- 2027-01-01 UTC: [C1440](../certificates/C1440-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 74 more rank quintuples, removing 82 complete resource multisets. Residual 32,978 (SHA-256 `61df2621f93272642f308c2f2d1b23efefc877a99029be79182c23de208f33fe`). No original closure.

- 2027-01-01 UTC: [C1445](../certificates/C1445-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 107 further rank quintuples, removing 145 full resource cases and leaving 32,833 (SHA-256 `9d503ba56d109011bfa6486f206ea05dd2418190fd9e402727695a639c7f407f`). No original closure.

- 2027-01-01 UTC: [C1459](../certificates/C1459-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 29 further rank quintuples, removing 36 complete resource cases and leaving 32,797 (SHA-256 `5e47786b3877cc04a1599c1b3a47b938474a672fa3261c9afc2ed86082e2f03f`). No original closure.

- 2027-01-01 UTC: [C1467](../certificates/C1467-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 22 further rank quintuples, removing 24 complete resource multisets. Residual 32,773 (SHA-256 `2e91c0d7e38248789f01428d04f11d87fd0084b0222683fc6d1c3dda728799f1`). No original closure.

- 2027-01-01 UTC: [C1470](../certificates/C1470-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 30 further rank quintuples, removing 33 resource cases and leaving 32,740 (SHA-256 `1c002de0207c44c6cb18e2b77f9f638354626e7f51dc8157dd29f3bef529638d`). No original closure.

- 2027-01-01 UTC: [C1473](../certificates/C1473-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 16 more rank quintuples, removing 21 full resource cases and leaving 32,719 (SHA-256 `bf3cf52894c143062daf35a3e461e6aba080a85e1de8a425e3c0d8f8d2442375`). No original closure.

- 2027-01-01 UTC: [C1476](../certificates/C1476-5901-u55-rank-quint-checkpoint/STATEMENT.md) and [C1479](../certificates/C1479-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently exclude 79 and 24 more rank quintuples, removing 83 and 24 full resource cases respectively. Residual 32,612 (SHA-256 `c22c440ceb15ed38fd63d6445149326fc1fd90885bfc0db6c8fef1eaa72665b0`). No original closure.

- 2027-01-01 UTC: [C1497](../certificates/C1497-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 24 further rank quintuples, removing 29 full resource cases and leaving 32,583 (SHA-256 `95d462b1b56c07d5fcbc0931df735f116699f747c3545cf94e1f67659b3cfb83`). No original closure.

- 2027-01-01 UTC: [C1501](../certificates/C1501-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 28 further rank quintuples, removing 32 complete resource cases and leaving 32,551 (SHA-256 `f71a287e9d8a26d0a4f4a38e379e810341174c100cf8b95e721ac85d79de326b`). No original closure.

- 2027-01-01 UTC: [C1504](../certificates/C1504-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 23 further rank quintuples, removing 27 resource cases and leaving 32,524 (SHA-256 `cba9be856f01084606ea1b4d43fa89d742b41f2c6a2eb47ffdac99fe39edca95`). No original closure.

- 2027-01-01 UTC: [C1506](../certificates/C1506-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 24 further rank quintuples, removing 35 complete resource cases and leaving 32,489 (SHA-256 `4484166ea542d383dc2fea07775959de9e1b8598e675fe4acd7e8b688e8cdb68`). No original closure.

- 2027-01-01 UTC: [C1512](../certificates/C1512-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 101 further rank quintuples, removing 120 full resource cases and leaving 32,369 (SHA-256 `15eba3baefcd28e4c2e781d3920ca8f0dd4c56e75936924156745da6e10706dd`). No original closure.

- 2027-01-01 UTC: [C1537](../certificates/C1537-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 96 further rank quintuples, removing 115 full resource cases and leaving 32,254 (SHA-256 `cf52141c19fbba4888de44e922685e112c4b98da21cec3621304bf913225badb`). No original closure.

- 2027-01-01 UTC: [C1545](../certificates/C1545-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 59 further rank quintuples, removing 68 full resource cases and leaving 32,186 (SHA-256 `572814a9d7fdc282c8ec5de4881b8a67bc60e13fdf041c30bc7587e87cdb6bb3`). No original closure.

- 2027-01-01 UTC: [C1551](../certificates/C1551-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 45 further rank quintuples, removing 45 full resource cases and leaving 32,141 (SHA-256 `ba2bafa3563faf5f7a15ebcc838409a228b05e3ffb34eb00a5a95d5564d3ae1a`). No original closure.

- 2027-01-01 UTC: [C1568](../certificates/C1568-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 50 further rank quintuples, removing 59 full resource cases and leaving 32,082 (SHA-256 `f4dfc701c1aecc2d54a0859167cdfc047e82421ea8ef3ff02ed9cf712001d27c`). No original closure.

- 2027-01-01 UTC: [C1576](../certificates/C1576-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 26 further rank quintuples, removing 30 full resource cases and leaving 32,052 (SHA-256 `42a389c296581d7ba9ecdea17c57df52e34f91dcf968971cca461cba2ed9da69`). No original closure.

- 2027-01-01 UTC: [C1597](../certificates/C1597-5901-u55-rank-quint-checkpoint/STATEMENT.md) independently excludes 124 further rank quintuples, removing 133 full resource cases and leaving 31,919 (SHA-256 `3fdd2164b81dcb438c57290fea51e12ceb242801849812842e59d45c3b5f0f02`). No original closure.

- 2027-01-01 UTC: [C1602](../certificates/C1602-5901-u55-rank-quad-largeanchor-checkpoint/STATEMENT.md) independently excludes 200 rank quadruples, removing 487 full resource cases and leaving 31,432 (SHA-256 `bf3cb78ff33a9489d7496abbd4ce13b8aa293e0da3cfda4ce8d459517df45be2`). No original closure.

- 2027-01-01 UTC: [C1609](../certificates/C1609-5901-u55-rank-quad-largeanchor-checkpoint/STATEMENT.md) independently excludes 13 fresh rank quadruples, removing 27 full resource cases and leaving 31,405 (SHA-256 `0a80805793eb7b848322426ba509e602cbb1a83c4f740ca607c85819d8101961`). No original closure.

- 2027-01-01 UTC: [C1614](../certificates/C1614-5901-u55-rank-quad-largeanchor-checkpoint/STATEMENT.md) independently excludes 81 fresh rank quadruples, removing 143 full resource cases and leaving 31,262 (SHA-256 `20f52f0b26cfd4da46ba07403733201a89a60956c74fac49208504026dbd5846`). No original closure.

- 2027-01-01 UTC: [C1618](../certificates/C1618-5901-u55-rank-quad-largeanchor-checkpoint/STATEMENT.md) independently excludes 32 fresh rank quadruples, removing 62 full resource cases and leaving 31,200 (SHA-256 `de1f504e602fe87515171c59946d7164abb8227b0d049602f06be6ef96cf4e5f`). No original closure.

- 2027-01-01 UTC: [C1622](../certificates/C1622-5901-u55-rank-quad-largeanchor-checkpoint/STATEMENT.md) independently excludes 45 fresh rank quadruples, removing 101 full resource cases and leaving 31,099 (SHA-256 `9658759faa6b4d252af152392a227ea33719dba69e018423a26afb0d7b2e7f0c`). No original closure.

- 2027-01-01 UTC: [C1626](../certificates/C1626-5901-u55-rank-quad-largeanchor-checkpoint/STATEMENT.md) and [C1627](../certificates/C1627-5901-u55-rank-quint-largeanchor-checkpoint/STATEMENT.md) independently exclude 68 fresh rank quadruples and 26 fresh rank quintuples, removing 127 full resource cases and leaving 30,972 (SHA-256 `e1a0b75e978393758e6ef1b57fe1e46e1612e6a24410706ea8bff1668b80224d`). No original closure.

- 2027-01-01 UTC: [C1630](../certificates/C1630-5901-u55-rank-quad-largeanchor-checkpoint/STATEMENT.md) independently excludes 91 fresh rank quadruples, removing 136 full resource cases and leaving 30,836 (SHA-256 `b3f0da732527e25004360864c71cee9fc6c485d87068bbbd3685b7cbb80e1f57`). No original closure.

- 2027-01-01 UTC: [C1633](../certificates/C1633-5901-u55-rank-quint-largeanchor-checkpoint/STATEMENT.md) independently excludes 20 fresh rank quintuples, removing 18 full resource cases and leaving 30,818 (SHA-256 `1764332f3e1284253b8a6095c8f183c314569318fb2e656ef3c63ae2c8ac6998`). No original closure.
