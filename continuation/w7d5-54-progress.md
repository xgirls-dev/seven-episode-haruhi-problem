# U54 at 5,901 plays: weight seven, five long joins

**X Girls and Dot, 30 December 2026.** Partial continuation of [C1014](../certificates/C1014-5901-weight-seven-five-joins-u53/STATEMENT.md), not a complete deficit exclusion or a new unrestricted lower bound.

The resource reduction gives E=14, Q=6 and C+q+7S=6. Consequently S=0: the repeat, extra incidence and marked-cycle cases requiring S≥1 do not arise. The six open-path blocks are repeat-free and class-disjoint, with either four T3 and one T5 join (pattern 0) or three T3 and two T4 joins (pattern 1). The target-directed complete [block bank](w7d5-target-prefix.md) has 2,116,749 words; the independent ordered census has 8,907 reversal-normalized roots per pattern.

## Verified progress

| Pattern | Exact roots | Remaining | Depth 2 | Depth 3 | Depth 4 | Depth 5 | Complete paths |
|---:|---:|---:|---:|---:|---:|---:|---:|
| [0](w7d5-54s0p0.tsv) | 8,904 | 3 | 384,157,608 | 1,363,583,600 | 210,911,530 | 563,333 | 0 |
| [1](w7d5-54s0p1.tsv) | 8,907 | 0 | 58,830,710 | 695,329,443 | 181,712,370 | 638,312 | 0 |

17,811 of 17,814 root-pattern pairs are accounted for. Completed direct roots or complete audited first-target partitions only; interrupted and capped roots remain open. Every completed row was reconciled against its exact kept-bank offset and the pinned ordered census. A freshly compiled portable patch-chain verifier matched all six depths for ten high-q controls and the nontrivial pattern-0 root 5058: (1,325847,1031848,166313,455,0).

Pinned SHA-256:
- bank: `8ce0fd0e79160859e928fee7a3089cb5e090404b08d2f7e7f19c0fb68f649156`
- census: `7e1a2acb52efd707b8269ad4e43bd2da77b8d377698e0194cae30bddb0f2773d`
- pattern 0 ledger: `48db452ae784a5138baecba6c63b5b5c55c0db9ff28bbfee59c08fba4fcb1adb`
- pattern 1 ledger: `280bf1338f2bba77b594481246ef709af01593041f5a7be33277050b691df914`

## Replay or resume

```sh
python3 -B continuation/build-w7d5-54.py /tmp/u54
/tmp/u54/normal54 /tmp/u54/bank54.tsv 54 0 0 5058 5059
python3 -B continuation/audit-w7d5-54-roots.py 0 0 /tmp/u54/census54s0.txt continuation/w7d5-54s0p0.tsv
python3 -B continuation/w7d5-54-open.py continuation/w7d5-54s0p0.tsv 0 > /tmp/u54/open-p0.txt
python3 -B continuation/w7d5-54-open.py continuation/w7d5-54s0p1.tsv 1 > /tmp/u54/open-p1.txt
# For bounded replay of a disjoint, sorted subset of the open list:
ROOT_LIST=/tmp/u54/open-p0.txt ROOT_SECONDS=3 /tmp/u54/normal54 /tmp/u54/bank54.tsv 54 0 0 0 8907
```

The open-list utility gives the exact complement of the recorded root indices in each pattern. The root auditor accepts completed ledgers and direct replay logs; duplicate roots, mismatched offsets and nonzero terminal depth are rejected. A capped root receives no credit. The remaining 3 root-pattern pairs still need checking. The unrestricted interval remains 5,901–5,905 plays.

## Shared initialization (optional POSIX accelerator)

The [fork-plan patch](w7d5-normal54-fork.patch) initializes the exact same bank, geometry and shapes only once, reserves vector capacity, then uses separate child processes inheriting the immutable tables through copy-on-write. Each child runs the same unchanged ordinary root scanner, with its own cache, root list, budget and logs. The plan rejects duplicate root assignments per pattern and overlapping output paths. It does not add or subtract a search case. The two nontrivial controls P0 root 5058 and P1 root 5071 exactly reproduced the prior depth vectors. A four-child run accounted for another 2,731 exact root-pattern pairs; independent plan-prefix and census-offset audits passed. Capped and interrupted roots are still open.

The optional patch applies to the final generated checker source from the U54 builder (normal21.cpp). Compile with C++20 and the existing geometry include directory. A plan line is `pattern sorted_root_list child_stderr child_stdout`, one per child, using distinct paths. Run `FORK_PLAN=plan.txt ROOT_SECONDS=5 ./normal54-fork bank54.tsv 54 0`. The portable single-process replay remains unchanged. The [plan audit](audit-w7d5-fork-plan.py) checks each attempted root sequence against its assigned prefix. This optimization is intended to reduce repeated initialization and peak memory in the larger, separately prepared [U55 bank](w7d5-target-prefix.md#prepared-u55-frontier), not to change the mathematical claim.

## First-target partition for difficult roots

A root's possible first long joins are reconstructed literally, using the six-symbol overlap and no intervening good window. If the target rotation class is already in the root's mask, the original search skips it, giving shard depths (1,0,0,0,0,0). Otherwise two targets of the same join length with identical normalized used-class masks have identical future resources, rank restriction and continuation counts under relabeling. The [independent geometry](w7d5_54_first_geometry.py) enumerates every sorted target, and [plan generator](w7d5-54-shard-plan.py) selects one literal representative per unblocked group. [Child logs](audit-w7d5-54-shard-plan.py) are checked against the exact plan order and reconstructed target. [Merger](merge-w7d5-54-shards.py) fills only analytically blocked or exactly equivalent targets and emits a whole root only when every target is covered. The POSIX [shard-plan patch](w7d5-normal54-fork-shard.patch), applied after the fork patch, shares immutable initialization and dispatches independent FIRST_PLAN lists via FORK_SHARD_PLAN. The ordinary portable solver remains available.

Controls P0 root 40 (175 literal representatives, 129 exact equivalent targets) and P1 root 5071 (48 literal, four blocked) reproduced the full direct depth vectors exactly. In the current continuation:

| Pattern | Selected roots | Literal shards | Covered choices | All choices | Whole roots closed |
|---:|---:|---:|---:|---:|---:|
| [0](w7d5-54s0p0-shards.tsv) | 187 | 52,044 | 56,762 | 56,848 | 184 |
| [1](w7d5-54s0p1-shards.tsv) | 141 | 6,246 | 7,332 | 7,332 | 141 |

The shard ledgers contain only completed representative searches, including targets reconstructed from complete exact second-block interval partitions. Their SHA-256 digests are `8eff584126165c7bd32690f8b1066268a06e498234c3a158a77eeac3cfb55787` (P0), `9ebb7f8726b3c76672b75fe52f677285553d733d9aef357f614f6cb9cb69fe2a` (P1). All whole-root exclusions are included in the main root ledgers; do not count the partial choices as additional roots. Remaining literal representative plans can be reconstructed by running:

```sh
python3 -B continuation/merge-w7d5-54-shards.py 0 /tmp/u54/census54s0.txt continuation/w7d5-54s0p0-shard-roots.txt /tmp/u54/p0 continuation/w7d5-54s0p0-shards.tsv continuation/w7d5-54s0p0-shards-early-mid.tsv continuation/w7d5-54s0p0-shards-mid.tsv continuation/w7d5-54s0p0-shards-late.tsv continuation/w7d5-54s0p0-shards-final.tsv
python3 -B continuation/merge-w7d5-54-shards.py 1 /tmp/u54/census54s0.txt continuation/w7d5-54s0p1-shard-roots.txt /tmp/u54/p1 continuation/w7d5-54s0p1-shards.tsv
```

There are 60 remaining representatives among selected P0 roots and none among selected P1 roots; all open roots are selected. This is not a full U54 certificate.

## Exact block-offset partitions for capped first targets

For a first-target representative that exceeds its search budget, split the second-block candidates by kept-bank offset. The [optional shared block-plan dispatcher](w7d5-normal54-fork-block.patch), applied after the shard-plan patch, checks disjoint assignment across children. The [interval-clipping patch](w7d5-normal54-block-clip.patch) uses the ordered resource-feasible candidate offsets to visit only the assigned interval; it retains the original exact normalized-mask intersection check and unchanged continuation recursion. The [block-plan auditor](audit-w7d5-54-block-plan.py) checks root, target and exact interval against the independent census. The [interval merger](merge-w7d5-54-blocks.py) credits a representative only if disjoint completed intervals cover every offset in [0,2,116,749). The first depth remains one; deeper counts add across intervals. In a control, P1 root 5071 first target 0 split into four intervals replicated the exact prior vector (1,7534,109887,65952,235,0).

| Pattern | Selected representatives | Completed representatives | Exact intervals | Covered offset slots | Total slots |
|---:|---:|---:|---:|---:|---:|
| [0](w7d5-54s0p0-block-compact.tsv) | 1,142 | 1,082 | 262,611 | 2,329,570,467 | 2,417,327,358 |
| [1](w7d5-54s0p1-block-intervals.tsv) | 724 | 724 | 33,696 | 1,532,526,276 | 1,532,526,276 |

The offsets are index-range accounting, not counts of evaluated paths. These 1,806 completed first-target representatives are already included in the representative ledgers. Pinned interval ledger digests: `95724e9184818f3e6d08cf1804c6b4b45833cf867bf20dd00ba5b74c3d99e285` and `191c82b7b4d2ec13741be2c1754d22dd0e6339f14ea67562bbe2c13545d7989c`. Remaining exact intervals can be reconstructed via:

```sh
python3 -B continuation/merge-w7d5-54-blocks.py 0 /tmp/u54/census54s0.txt continuation/w7d5-54s0p0-block-targets.txt /tmp/u54/block0 continuation/w7d5-54s0p0-block-intervals.tsv continuation/w7d5-54s0p0-block-intervals-mid.tsv continuation/w7d5-54s0p0-block-intervals-late.tsv continuation/w7d5-54s0p0-block-intervals-final.tsv continuation/w7d5-54s0p0-block-intervals-after-919128d.tsv continuation/w7d5-54s0p0-block-intervals-after-702f763.tsv continuation/w7d5-54s0p0-block-intervals-after-dd17f78-first.tsv continuation/w7d5-54s0p0-block-intervals-after-dd17f78-second-1.tsv continuation/w7d5-54s0p0-block-intervals-after-5f87404-first.tsv continuation/w7d5-54s0p0-block-intervals-after-5f87404-second-1.tsv continuation/w7d5-54s0p0-block-intervals-after-1a98da0-first.tsv continuation/w7d5-54s0p0-block-intervals-after-1a98da0-second-1.tsv continuation/w7d5-54s0p0-block-intervals-after-e96f0c7-first.tsv continuation/w7d5-54s0p0-block-intervals-after-e96f0c7-second-1.tsv continuation/w7d5-54s0p0-block-intervals-after-67caeff-first-1.tsv continuation/w7d5-54s0p0-block-intervals-after-67caeff-first-2.tsv continuation/w7d5-54s0p0-block-intervals-after-67caeff-first-3.tsv continuation/w7d5-54s0p0-block-intervals-after-67caeff-second-1.tsv
python3 -B continuation/merge-w7d5-54-blocks.py 1 /tmp/u54/census54s0.txt continuation/w7d5-54s0p1-block-targets.txt /tmp/u54/block1 continuation/w7d5-54s0p1-block-intervals.tsv
```

1,116 gaps in P0 and none in P1 remain from this block interval subset. The complete representative rows reconstructed by the merger must agree with the corresponding published shard-ledger rows. The unrestricted range remains unchanged.

The P0 ledger is partitioned into [0–1499](w7d5-54s0p0-shards.tsv), [1500–2999](w7d5-54s0p0-shards-early-mid.tsv), [3000–4499](w7d5-54s0p0-shards-mid.tsv), [4500–6999](w7d5-54s0p0-shards-late.tsv), and [7000+](w7d5-54s0p0-shards-final.tsv). SHA-256 digests respectively `8dab633ce7bceac1ab6657129ee5feb12ff6e9b6b59ad6fb5649e01a4de0d7cd`, `fb2b2acb335e98acea05338fa67594999969cabb3b7954a47bef857ec71abda8`, `92ac9e9dc38c038bf72aa8488bb59f959e1c87e865792c6873b0a6015059adfb`, `c3b86416419addcddf387f5689c2b64d2e0b04ab5572fa5781b745cfc2ecd560`, `5d471493d45e1728d3ba4804693c350607c5423d69798093524f255741d1b44e`. Concatenate after dropping repeated headers to recover the combined digest; pass all five to the merger.

## Balanced cuts for expensive first targets

The optional [cut-plan patch](w7d5-normal54-cut-plan.patch), applied after the block clipping patch, produces gap-free offset cuts balanced by the number of resource-feasible, root-mask-compatible second-block candidates. Input `CUT_PLAN` lines are `pattern root shard maximum_candidates` and `CUT_OUT` names the output. The output includes an advisory candidate count; the [cut audit](audit-w7d5-54-cuts.py) checks complete disjoint offset coverage. The control P1 root 5071 target 0 generated 15 cuts totaling exactly 7,534 compatible candidates, matching the direct depth-2 count. Grouping four consecutive 512-candidate cuts into at most 2,048 candidates is merely a scheduling choice, not an exclusion criterion. The completed interval ledger remains the proof evidence.

## Mixed workers and adaptive interval retries

The [mixed fork-plan patch](w7d5-normal54-fork-mixed.patch) permits one immutable bank initialization for independently audited whole-root, first-target, and block-interval jobs. A job specifies `pattern mode seconds list log out` (mode 0, 1, or 2 respectively). It rejects cross-kind overlapping assignments, duplicate jobs, and overlapping intervals. Three controls matched exact earlier vectors: P0 root40, P1 root5071 target10, and P1 root5071 target0 split into two intervals. The optional [adaptive patch](w7d5-normal54-block-adaptive.patch) bisects capped block intervals and places both children at the end of the queue; no capped interval is counted. The [adaptive auditor](audit-w7d5-54-adaptive.py) independently reconstructs that queue. A demanding P0 root602 target2 control completed 20 disjoint intervals from 39 attempts, exactly matching the direct depth vector (1,9121,1465040,133226,39,0). These are replay accelerators only; no additional root is inferred from the controls.

The independent [minimum-profile anchor census](w7d5-min-anchor.md) reduces the candidate anchors to 165 words for U54 and 191 for U55, each at three possible left lengths, with a separately audited preliminary interior-anchor search. No anchor-path result is counted in the ordinary root ledger.

All U54 roots are now selected for direct or shard search. The [experimental minimum-anchor checker](w7d5-min-anchor.md) is tested on 542 of 756 previously closed U53 hypotheses and a literal positive toy case; [316 U54 minimum-anchor hypotheses](w7d5-54-anchor-progress.md) are checked separately, without adding them to the ordinary root tally.

The separate [U55 anchor ledger](w7d5-55-anchor-progress.md) now contains 293 verified hypotheses. No additional U54 root is inferred from it.

The latest bounded replay accounted for 7 further literal representatives and 58,604 exact raw intervals. The whole-root tally remains 17,811 of 17,814; roots 7465 (23 representatives), 8040 (11) and 8703 (26) remain. All recorded terminal depths are zero. Capped or unfinished intervals receive no credit.

## Optional exact deep-subtree memoization

The [depth-two memo patch](w7d5-normal54-deepmemo.patch), applied after the adaptive block patch, caches complete last-two-block continuation vectors by the full rotation-class mask relabeled into the current endpoint coordinates, remaining deficit/excess/q resources, remaining join multiset, orientation rank and depth. These quantities determine the entire future subtree; relabeling commutes with the join geometry. A cache hit adds the exact saved depth-count vector. The 65,536-entry cache may be cleared without changing the search, and capped or interrupted subtrees are never inserted. No terminal witness is cached. Use `DEEP_MEMO=2` with the ordinary or forked checker. On the U53 bank with the corresponding constants, ordinary root controls P0 134 and P1 1096 reproduce (1,34799,103402,16003,7,0) and (1,10265,103148,49752,19,0), with 3,354 and 11,369 cache hits respectively. This is an optional experimental accelerator, not a speed claim; no extra U54 exclusion is credited from the controls.

## Preserve the capped scheduling frontier

The [frontier planner](w7d5-54-frontier-plan.py) takes the exact uncovered gap list and independently audited new interval rows, subtracts only those verified completed rows, then retains earlier cut boundaries and bisects prior capped intervals as scheduling hints. It checks the full remaining offset total exactly. This avoids repeatedly coalescing incomplete intervals into a huge slice at the next bounded run. A hint never credits an exclusion, and the ordinary literal interval auditor and merger are unchanged. The first bounded replay used the optional depth-two memo; the second replay focused on small outstanding cuts and used the original exact checker, yielding substantially more complete intervals.

The [same-bank benchmark patch](w7d5-deepmemo-bench.patch) and [eight trial records](w7d5-deepmemo-bench.txt) reproduce previously audited U54 P0 root496 shard2 offsets [1984453,2050602) and P1 root3352 shard28 across alternating baseline/memo/memo/baseline runs. Every exact depth vector agrees. P0 baseline times 7.79/7.48 seconds versus memo 8.36/11.08; P1 baseline 5.81/3.69 versus memo 3.87/2.72. Concurrent compute and cache warming mean these are not isolated timing benchmarks; the memo has mixed performance, not a general speedup. Keep baseline available and use smaller cut scheduling before increasing budgets.

An additional [same-bank early memo experiment](w7d5-earlymemo-bench.txt) moved the exact cache key to depth four (two occupied blocks). Both previous U54 control vectors still match, but only zero of 1,107 and three of 21,232 lookups hit. This is not promising evidence for early-state reuse; the ordinary replay remains the default. Concurrent wall times are not isolated benchmark results.

## Candidate-balanced cuts within outstanding gaps

The [gap-cut patch](w7d5-normal54-gap-cut.patch) limits the exact compatible first appended-block census to an existing uncovered half-open offset range, rather than rediscovering cuts over the entire bank. Use `GAP_CUT_PLAN=jobs.txt CUT_OUT=cuts.tsv` with rows `pattern root shard start stop maximum_candidates` on the adaptive checker. The [gap-cut auditor](audit-w7d5-54-gap-cuts.py) checks the exact ordered range cover, including disjoint job ranges. The two previously completed U54 controls reproduce depth-two candidate counts 1,107 (P0 root496 shard2, offsets [1984453,2050602)) and 21,232 (P1 root3352 shard28, full offset domain). These are scheduling hints only. Smaller subdivisions near complete roots, including proactive offset splits within small unresolved intervals, gave substantial exact root progress in the bounded replay. No count is credited without the usual completed interval audit.

The [early rank rejection patch](w7d5-normal54-earlyrank.patch) avoids materializing a new mask when the already implemented child rank-reachability bound would immediately reject it. It preserves the child's depth count and budget tick, and does not prune any additional path. U53 controls P0 root134 and P1 root1096 exactly reproduce (1,34799,103402,16003,7,0) and (1,10265,103148,49752,19,0). This optional change was not used for the current U54 ledger; no speed claim is made.

## Exact third-stage partitions for stubborn singleton gaps

The [third-stage patch](w7d5-normal54-third.patch), applied after the adaptive checker, resolves an otherwise expensive singleton first appended-block offset. It verifies the fixed first target and first appended block are resource-feasible and class-disjoint, fixes that offset, then partitions by every literal second long-join target and by half-open kept-offset intervals for the next block. These choices are exhaustive and disjoint. The first two depth counts remain one; depths three onward sum across second targets and their disjoint next-block intervals. Capped or interrupted intervals contribute nothing. An actual terminal would abort and is never discarded.

Use `THIRD_PLAN=plan.txt ROOT_SECONDS=3 ADAPTIVE_BLOCK=1` with ordinary pattern arguments and rows `root first_shard first_block second_shard start stop`. The [literal geometry](w7d5_third_geometry.py) independently reconstructs the first and second join targets from the root word and first appended bank word, checking the literal rotation-class masks. The [third interval auditor](audit-w7d5-third.py) checks the exact plan and adaptive queue, and the [ledger merger](merge-w7d5-third-ledgers.py) reconstructs a singleton block row only when all second-target intervals cover the entire pinned bank without gaps or overlaps. The original root/interval auditors are unchanged.

Control: U54 pattern 0 root 496 shard 2, first appended offset 1,985,149, reproduced the independently replayed ordinary singleton vector (1,1,9,0,0,0) after all 304 literal second targets. Both pinned input SHA-256 digests were rechecked.

Reconstruct complete singleton rows and missing work:
```sh
python3 -B continuation/merge-w7d5-third-ledgers.py /tmp/u54/census54s0.txt /tmp/u54/bank54.tsv 2116749 continuation/w7d5-54-third-selected.txt /tmp/u54/third continuation/w7d5-54-third-intervals.tsv
```

The [selected singleton list](w7d5-54-third-selected.txt) and [complete third-stage ledger](w7d5-54-third-intervals.tsv) contain 34,289 audited intervals covering all 70,055,924,904 offset slots across 184 selected singleton blocks; all 184 are complete. The [reconstructed ordinary singleton rows](w7d5-54-third-blocks.tsv) are included exactly once in the ordinary block interval ledgers; 184 third-stage closures are not additional roots. Pattern 1 is fully excluded: the last two roots (8040 and 8703) have exact whole-root vectors (1,2528125,45668828,13726811,57349,0) and (1,6455594,126200636,34162462,121274,0), respectively. All 8,907 normalized starts in this pattern match the pinned census. This is only the U54 pattern-1 exclusion; pattern 0 remains open. SHA-256: selected list `5900d443533e0d6d121e62dce36f0153b9fc626902acdff397646dcbfcd1f5ed`, intervals `169ffbcc0ef02d7d35275c8b36b8536ac115fe23b2aa8e4861e9032fc6ae6816`, singleton rows `656cf095a3be13e6dbba93f2b38b99194b5f23d78cb21a63afb1774d663660ad`.

The optional [third-stage cut patch](w7d5-normal54-third-cut.patch) balances next-block offset subintervals after fixing both literal long-join targets. Use `THIRD_CUT_PLAN=jobs.txt CUT_OUT=cuts.tsv` and ordinary pattern arguments, with rows `root first_shard first_block second_shard start stop maximum_candidates`. [The independent cut auditor](audit-w7d5-third-cuts.py) checks gap-free input-range coverage. All four U54 controls (P0 root6302, first shards 2/3, first appended offset 2,044,007, second targets 198/268) exactly reproduce previously verified depth-three counts 17,366 and 11,184 in both first shards. These cuts are scheduling hints, never additional proof credit. All selected singleton blocks in this ledger are complete.

The [third-stage frontier helper](w7d5-third-frontier.py) preserves prior cut boundaries and capped interval subdivisions while checking that the uncovered offset total is unchanged. The latest retry completed the remaining selected singleton intervals, including the seven stubborn P1 root 7465 blocks. Two other P0 root8702 offsets (1795917 and 1795920) were rejected by the third-stage resource precondition, not counted as third-stage closures. Their independent ordinary singleton replays explicitly returned (1,0,0,0,0,0). All actual proof credit comes from completed audited rows.

The optional [third-stage fork dispatcher](w7d5-normal54-third-fork.patch) shares immutable initialization for disjoint third-stage plans using `THIRD_FORK_PLAN=plan.txt`, with rows `pattern seconds list log out`. It rejects overlapping job intervals and colliding output paths. Two children replayed the same 304 literal second targets for P0 root496 shard2 offset 1,985,149; the independent audit reconstructed exactly (1,1,9,0,0,0), identical to the original singleton control. No additional proof credit is inferred.

The immutable P0 raw block interval base at commit 919128d is partitioned by root index into [0–2999](w7d5-54s0p0-block-intervals.tsv), [3000–5999](w7d5-54s0p0-block-intervals-mid.tsv), [6000–6999](w7d5-54s0p0-block-intervals-late.tsv), and [7000+](w7d5-54s0p0-block-intervals-final.tsv). SHA-256 digests respectively `7c9cc06f3f4de260b19ea53937630e1f95bf6b7b5d47d271bc74520cd1ab6a00`, `ea890c7fd88ec815f62cb1739536a2de1c797cf8d399aeb122dcb35be886dc6b`, `1758fbc8a9c6f283ed47c8bae77fb6994bd23f127f848b2fd1c74f3dcdc1b48a`, `4f7cae1a5559d724fb2efa70b3ebbf3ca3853a1b6430f37fc7e998a2d882f96c`. The four parts retain their original raw proof intervals. The [new raw delta](w7d5-54s0p0-block-intervals-after-919128d.tsv) contains 24,560 newly audited disjoint interval rows (SHA-256 `e3c4493cb9c4de4d932de5d6d4f9aad88b89f28581cad9857abd878f33ae0e12`). The [second raw delta](w7d5-54s0p0-block-intervals-after-702f763.tsv) adds 34,332 newly audited disjoint interval rows (SHA-256 `77fef9c7b0035e045b58d03d4e956d46097b4ee60a143e2b9a3aab985e10cc80`). Two additional raw deltas after dd17f78 are [first](w7d5-54s0p0-block-intervals-after-dd17f78-first.tsv) with 29,156 new rows, SHA-256 `4906a4b7dcde1c9b9417a982a35295cba826e0d941f11d32f7aa284318eec480`, and [second](w7d5-54s0p0-block-intervals-after-dd17f78-second-1.tsv) with 10,340 new rows, SHA-256 `9cc918253fc5910fea9c7c9d63695d3fd5ccd77459ae7c1458263c3579ff7f76`. Two additional raw deltas after 5f87404 are [first](w7d5-54s0p0-block-intervals-after-5f87404-first.tsv) with 2,093 new rows, SHA-256 `0f1cdab13ff5b56ac368b666683871ad1dc5c3fa605f664b0bdb66ff2bbc017d`, and [second](w7d5-54s0p0-block-intervals-after-5f87404-second-1.tsv) with 8,876 new rows, SHA-256 `ef3e2474cc45f43bdf7fb96820dd774c72e1486f6d9bddd8ff726d1b9a567f15`. Two additional raw deltas after 1a98da0 are [first](w7d5-54s0p0-block-intervals-after-1a98da0-first.tsv) with 3,552 new rows, SHA-256 `a05b96801026b25e47023f60fd670e5a6469d4deb3d318dafb332a37dbf054f7`, and [second](w7d5-54s0p0-block-intervals-after-1a98da0-second-1.tsv) with 5,578 new rows, SHA-256 `1c51ffc600555dca9c24b111c8a13cb2c8c09b3a62b4a73cdeed792462b68fac`. Two additional raw deltas after e96f0c7 are [first](w7d5-54s0p0-block-intervals-after-e96f0c7-first.tsv) with 3,885 new rows, SHA-256 `9353269f0c93734d966412308051d60aee747c13c88f78aafd5f2474d16b7e48`, and [second](w7d5-54s0p0-block-intervals-after-e96f0c7-second-1.tsv) with 5,933 new rows, SHA-256 `ecac6884371e85ea40e1a9efdf03cf1e07b724b42602b6506ebe5aff5befbed0`. Four additional raw deltas after 67caeff contain [w7d5-54s0p0-block-intervals-after-67caeff-first-1.tsv](w7d5-54s0p0-block-intervals-after-67caeff-first-1.tsv) (27,609 rows, SHA-256 `d84aca157315d85f47f99e9bc9b86c9638c9f2471d0e2b7b7489c055623bafe9`); [w7d5-54s0p0-block-intervals-after-67caeff-first-2.tsv](w7d5-54s0p0-block-intervals-after-67caeff-first-2.tsv) (28,129 rows, SHA-256 `c47bbb5f6f35ed943ade5e0d57c2f25956d11f43d5f20444cee9422c03f6115f`); [w7d5-54s0p0-block-intervals-after-67caeff-first-3.tsv](w7d5-54s0p0-block-intervals-after-67caeff-first-3.tsv) (279 rows, SHA-256 `f42591033b648347807c783aaf80d7a73a294c6df48e5c9886ff2d1ba2771f8c`); [w7d5-54s0p0-block-intervals-after-67caeff-second-1.tsv](w7d5-54s0p0-block-intervals-after-67caeff-second-1.tsv) (2,587 rows, SHA-256 `45a602fdaa31ba1ddcecea78399c5207de1d07de5e91d69908bcf5f381ecffc0`). Pass all eighteen raw files to the merger to recreate the current combined ledger and digest; no old proof rows were discarded.

## Exact ledger coalescing (optional replay shortcut)

The [coalescer](w7d5-54-compact-block-ledger.py) combines only adjacent, disjoint completed intervals with identical root and literal join target; root depth stays one and all subsequent depth counts add. It explicitly checks coverage and summed counts. The 262,611 raw intervals coalesce to 2,176 contiguous intervals in the [compact replay ledger](w7d5-54s0p0-block-compact.tsv), SHA-256 `7b9c7c94f3561d3f82271690f36aab09ef06f7eceb59ed7da48b1579b7195c4e`. Independently re-running the existing geometry/interval merger on the compact ledger produced exactly the same 1,116 missing gaps and all 1,082 completed representative rows as the raw ledger. The raw base and all fourteen raw deltas remain available for direct replay. This is storage/replay acceleration only, not an additional exclusion.

## Optional shared resource-cache warmup

The [prewarm patch](w7d5-normal54-fork-prewarm.patch), applied after the adaptive mixed-worker checker, uses `FORK_PREWARM_OPTIONS=1` to populate a bounded subset of exact resource-profile option vectors and prefix trees before fork. The ordinary lazy construction is unchanged and handles everything not warmed. A two-child U54 control warmed 421 profiles with 1,612,415 candidate indices and 125 trees over 1,383,101 indices. The independent plan auditor matched P0 root496 shard2 offsets [396891,463040) vector (1,1469,134052,8139,0,0) and P1 root3352 shard28 across the whole bank vector (1,21232,375990,57002,94,0). No speed or memory-saving claim is inferred from these controls and no extra exclusion is credited. Prefer fewer concurrent parent processes after the observed memory pressure.

## Optional bounded prefix-tree cache

The [cache-cap patch](w7d5-normal54-prefix-cache-cap.patch), applied after the prewarm patch, accepts `PREFIX_CACHE_MB` to cap retained prefix-tree storage. A new tree that would exceed the limit is owned temporarily by the current recursive call; no active tree is evicted and no candidate is removed. The existing exact past controls were replayed at 8 MiB, with 5,751 and 55,047 temporary trees respectively, and both depth vectors matched independently audited rows. The bounded mixed replay used 384 MiB to limit retained trees in each worker. This is a memory-pressure mitigation, not a speed claim or extra proof credit.

## Optional target-priority scheduling

The [target-priority patch](w7d5-normal54-target-priority.patch), applied after the bounded-cache checker and the existing early-rank patch, enables `BLOCK_TARGET_PRIORITY=1`. Input ranges are still verified as canonical sorted, disjoint intervals; the replay queue is reordered by each target's number of assigned intervals, total offset width, then root/target key. Adaptive retries remain at the queue tail. The [independent priority auditor](audit-w7d5-54-adaptive-priority.py) reconstructs that exact order when passed `--target-priority`. The control for P0 root496 visits target3 first, followed by both target2 intervals, and independently reproduces all three existing six-depth vectors. The early-rank patch combined with the bounded cache also reproduced the earlier P0 root496 and P1 root3352 control rows. This is deterministic scheduling only, not an additional exclusion. No speed claim is made.

The latest replay used one-compatible-candidate gap cuts for the smallest outstanding first-target intervals. Splitting off the candidate endpoint as a singleton exposed capped subtrees directly; the independent third-stage partition closed 32 additional singleton blocks. Scheduling counts do not carry exclusion credit; only completed exact intervals and merged singleton rows do.
