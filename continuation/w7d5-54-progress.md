# U54 at 5,901 plays: weight seven, five long joins

**X Girls and Dot, 30 December 2026.** Partial continuation of [C1014](../certificates/C1014-5901-weight-seven-five-joins-u53/STATEMENT.md), not a complete deficit exclusion or a new unrestricted lower bound.

The resource reduction gives E=14, Q=6 and C+q+7S=6. Consequently S=0: the repeat, extra incidence and marked-cycle cases requiring S≥1 do not arise. The six open-path blocks are repeat-free and class-disjoint, with either four T3 and one T5 join (pattern 0) or three T3 and two T4 joins (pattern 1). The target-directed complete [block bank](w7d5-target-prefix.md) has 2,116,749 words; the independent ordered census has 8,907 reversal-normalized roots per pattern.

## Verified progress

| Pattern | Exact roots | Remaining | Depth 2 | Depth 3 | Depth 4 | Depth 5 | Complete paths |
|---:|---:|---:|---:|---:|---:|---:|---:|
| [0](w7d5-54s0p0.tsv) | 8,863 | 44 | 265,028,374 | 717,638,561 | 93,713,877 | 182,004 | 0 |
| [1](w7d5-54s0p1.tsv) | 8,894 | 13 | 40,961,459 | 368,378,744 | 83,766,747 | 228,150 | 0 |

17,757 of 17,814 root-pattern pairs are accounted for. Completed direct roots or complete audited first-target partitions only; interrupted and capped roots remain open. Every completed row was reconciled against its exact kept-bank offset and the pinned ordered census. A freshly compiled portable patch-chain verifier matched all six depths for ten high-q controls and the nontrivial pattern-0 root 5058: (1,325847,1031848,166313,455,0).

Pinned SHA-256:
- bank: `8ce0fd0e79160859e928fee7a3089cb5e090404b08d2f7e7f19c0fb68f649156`
- census: `7e1a2acb52efd707b8269ad4e43bd2da77b8d377698e0194cae30bddb0f2773d`
- pattern 0 ledger: `29ed8a3f3390037c7dd1382676205003f6de46eb5312d588f11310b613bf8905`
- pattern 1 ledger: `17eedc63c1453c913aee75eaab06636b44bcbe1a2fc8d12db3da8c086a4cd117`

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

The open-list utility gives the exact complement of the recorded root indices in each pattern. The root auditor accepts completed ledgers and direct replay logs; duplicate roots, mismatched offsets and nonzero terminal depth are rejected. A capped root receives no credit. The remaining 57 root-pattern pairs still need checking. The unrestricted interval remains 5,901–5,905 plays.

## Shared initialization (optional POSIX accelerator)

The [fork-plan patch](w7d5-normal54-fork.patch) initializes the exact same bank, geometry and shapes only once, reserves vector capacity, then uses separate child processes inheriting the immutable tables through copy-on-write. Each child runs the same unchanged ordinary root scanner, with its own cache, root list, budget and logs. The plan rejects duplicate root assignments per pattern and overlapping output paths. It does not add or subtract a search case. The two nontrivial controls P0 root 5058 and P1 root 5071 exactly reproduced the prior depth vectors. A four-child run accounted for another 2,731 exact root-pattern pairs; independent plan-prefix and census-offset audits passed. Capped and interrupted roots are still open.

The optional patch applies to the final generated checker source from the U54 builder (normal21.cpp). Compile with C++20 and the existing geometry include directory. A plan line is `pattern sorted_root_list child_stderr child_stdout`, one per child, using distinct paths. Run `FORK_PLAN=plan.txt ROOT_SECONDS=5 ./normal54-fork bank54.tsv 54 0`. The portable single-process replay remains unchanged. The [plan audit](audit-w7d5-fork-plan.py) checks each attempted root sequence against its assigned prefix. This optimization is intended to reduce repeated initialization and peak memory in the larger, separately prepared [U55 bank](w7d5-target-prefix.md#prepared-u55-frontier), not to change the mathematical claim.

## First-target partition for difficult roots

A root's possible first long joins are reconstructed literally, using the six-symbol overlap and no intervening good window. If the target rotation class is already in the root's mask, the original search skips it, giving shard depths (1,0,0,0,0,0). Otherwise two targets of the same join length with identical normalized used-class masks have identical future resources, rank restriction and continuation counts under relabeling. The [independent geometry](w7d5_54_first_geometry.py) enumerates every sorted target, and [plan generator](w7d5-54-shard-plan.py) selects one literal representative per unblocked group. [Child logs](audit-w7d5-54-shard-plan.py) are checked against the exact plan order and reconstructed target. [Merger](merge-w7d5-54-shards.py) fills only analytically blocked or exactly equivalent targets and emits a whole root only when every target is covered. The POSIX [shard-plan patch](w7d5-normal54-fork-shard.patch), applied after the fork patch, shares immutable initialization and dispatches independent FIRST_PLAN lists via FORK_SHARD_PLAN. The ordinary portable solver remains available.

Controls P0 root 40 (175 literal representatives, 129 exact equivalent targets) and P1 root 5071 (48 literal, four blocked) reproduced the full direct depth vectors exactly. In the current continuation:

| Pattern | Selected roots | Literal shards | Covered choices | All choices | Whole roots closed |
|---:|---:|---:|---:|---:|---:|
| [0](w7d5-54s0p0-shards.tsv) | 187 | 51,208 | 55,834 | 56,848 | 143 |
| [1](w7d5-54s0p1-shards.tsv) | 141 | 6,155 | 7,221 | 7,332 | 128 |

The shard ledgers contain only completed representative searches, including targets reconstructed from complete exact second-block interval partitions. Their SHA-256 digests are `6bb6ebb79cb5be1b8972ba13b04e4530edc3930f71efc4efa98ef5f0dc1a6e05` (P0), `1aa4c0bf3731f49aef32504c444ad69c6bad10750501c31bbb1b816b31fcbc95` (P1). All whole-root exclusions are included in the main root ledgers; do not count the partial choices as additional roots. Remaining literal representative plans can be reconstructed by running:

```sh
python3 -B continuation/merge-w7d5-54-shards.py 0 /tmp/u54/census54s0.txt continuation/w7d5-54s0p0-shard-roots.txt /tmp/u54/p0 continuation/w7d5-54s0p0-shards.tsv continuation/w7d5-54s0p0-shards-early-mid.tsv continuation/w7d5-54s0p0-shards-mid.tsv continuation/w7d5-54s0p0-shards-late.tsv continuation/w7d5-54s0p0-shards-final.tsv
python3 -B continuation/merge-w7d5-54-shards.py 1 /tmp/u54/census54s0.txt continuation/w7d5-54s0p1-shard-roots.txt /tmp/u54/p1 continuation/w7d5-54s0p1-shards.tsv
```

There are 896 remaining representatives among all selected P0 roots and 91 among selected P1 roots; all open roots are selected. This is not a full U54 certificate.

## Exact block-offset partitions for capped first targets

For a first-target representative that exceeds its search budget, split the second-block candidates by kept-bank offset. The [optional shared block-plan dispatcher](w7d5-normal54-fork-block.patch), applied after the shard-plan patch, checks disjoint assignment across children. The [interval-clipping patch](w7d5-normal54-block-clip.patch) uses the ordered resource-feasible candidate offsets to visit only the assigned interval; it retains the original exact normalized-mask intersection check and unchanged continuation recursion. The [block-plan auditor](audit-w7d5-54-block-plan.py) checks root, target and exact interval against the independent census. The [interval merger](merge-w7d5-54-blocks.py) credits a representative only if disjoint completed intervals cover every offset in [0,2,116,749). The first depth remains one; deeper counts add across intervals. In a control, P1 root 5071 first target 0 split into four intervals replicated the exact prior vector (1,7534,109887,65952,235,0).

| Pattern | Selected representatives | Completed representatives | Exact intervals | Covered offset slots | Total slots |
|---:|---:|---:|---:|---:|---:|
| [0](w7d5-54s0p0-block-intervals.tsv) | 580 | 421 | 8,164 | 973,635,838 | 1,227,714,420 |
| [1](w7d5-54s0p1-block-intervals.tsv) | 724 | 633 | 9,622 | 1,399,173,633 | 1,532,526,276 |

The offsets are index-range accounting, not counts of evaluated paths. These 1,054 completed first-target representatives are already included in the representative ledgers. Pinned interval ledger digests: `5fa94ae1a15b0e037e4195117ddd7895a66be5f0782a8f1714702539e6ec2c37` and `b040bdd50ed4849345fad404f9d28c576d2d47603495e3928fef02fe01496e19`. Remaining exact intervals can be reconstructed via:

```sh
python3 -B continuation/merge-w7d5-54-blocks.py 0 /tmp/u54/census54s0.txt continuation/w7d5-54s0p0-block-targets.txt /tmp/u54/block0 continuation/w7d5-54s0p0-block-intervals.tsv
python3 -B continuation/merge-w7d5-54-blocks.py 1 /tmp/u54/census54s0.txt continuation/w7d5-54s0p1-block-targets.txt /tmp/u54/block1 continuation/w7d5-54s0p1-block-intervals.tsv
```

221 gaps in P0 and 109 in P1 remain from this block interval subset. The complete representative rows reconstructed by the merger must agree with the corresponding published shard-ledger rows. The unrestricted range remains unchanged.

The P0 ledger is partitioned into [0–1499](w7d5-54s0p0-shards.tsv), [1500–2999](w7d5-54s0p0-shards-early-mid.tsv), [3000–4499](w7d5-54s0p0-shards-mid.tsv), [4500–6999](w7d5-54s0p0-shards-late.tsv), and [7000+](w7d5-54s0p0-shards-final.tsv). SHA-256 digests respectively `85bea870b1bf03223f3e932602809283ef136cafc095493a6e35761234725ad6`, `851524a8d8214570bb2ab784e93bb73b370ecfd1dce4b506a6adc13f5474a35f`, `38669f883ac4b09966bb28a8f4ab0142e7db430ee46249703406b8ce69de267e`, `d1ce0a1f1ad597940e95046ca347b9d2e3b069b51eb1dc74dee2d94edfe3ab1c`, `a94c4d0753154ad80fec5dca62edd2db56dec96c87b789cec7ebf428feaefa69`. Concatenate after dropping repeated headers to recover the combined digest; pass all five to the merger.

## Balanced cuts for expensive first targets

The optional [cut-plan patch](w7d5-normal54-cut-plan.patch), applied after the block clipping patch, produces gap-free offset cuts balanced by the number of resource-feasible, root-mask-compatible second-block candidates. Input `CUT_PLAN` lines are `pattern root shard maximum_candidates` and `CUT_OUT` names the output. The output includes an advisory candidate count; the [cut audit](audit-w7d5-54-cuts.py) checks complete disjoint offset coverage. The control P1 root 5071 target 0 generated 15 cuts totaling exactly 7,534 compatible candidates, matching the direct depth-2 count. Grouping four consecutive 512-candidate cuts into at most 2,048 candidates is merely a scheduling choice, not an exclusion criterion. The completed interval ledger remains the proof evidence.

## Mixed workers and adaptive interval retries

The [mixed fork-plan patch](w7d5-normal54-fork-mixed.patch) permits one immutable bank initialization for independently audited whole-root, first-target, and block-interval jobs. A job specifies `pattern mode seconds list log out` (mode 0, 1, or 2 respectively). It rejects cross-kind overlapping assignments, duplicate jobs, and overlapping intervals. Three controls matched exact earlier vectors: P0 root40, P1 root5071 target10, and P1 root5071 target0 split into two intervals. The optional [adaptive patch](w7d5-normal54-block-adaptive.patch) bisects capped block intervals and places both children at the end of the queue; no capped interval is counted. The [adaptive auditor](audit-w7d5-54-adaptive.py) independently reconstructs that queue. A demanding P0 root602 target2 control completed 20 disjoint intervals from 39 attempts, exactly matching the direct depth vector (1,9121,1465040,133226,39,0). These are replay accelerators only; no additional root is inferred from the controls.

The independent [minimum-profile anchor census](w7d5-min-anchor.md) reduces the candidate anchors to 165 words for U54 and 191 for U55, each at three possible left lengths, with a separately audited preliminary interior-anchor search. No anchor-path result is counted in the ordinary root ledger.

All U54 roots are now selected for direct or shard search. The [experimental minimum-anchor checker](w7d5-min-anchor.md) is tested on 542 of 756 previously closed U53 hypotheses and a literal positive toy case; [313 U54 minimum-anchor hypotheses](w7d5-54-anchor-progress.md) are checked separately, without adding them to the ordinary root tally.

The separate [U55 anchor ledger](w7d5-55-anchor-progress.md) now contains 230 verified hypotheses. No additional U54 root is inferred from it.

The latest bounded mixed run added three exact roots in each pattern, 27 P0 and 44 P1 literal representatives, and 1,268 audited intervals across both patterns. All terminal depths remain zero in these scoped searches.

## Optional exact deep-subtree memoization

The [depth-two memo patch](w7d5-normal54-deepmemo.patch), applied after the adaptive block patch, caches complete last-two-block continuation vectors by the full rotation-class mask relabeled into the current endpoint coordinates, remaining deficit/excess/q resources, remaining join multiset, orientation rank and depth. These quantities determine the entire future subtree; relabeling commutes with the join geometry. A cache hit adds the exact saved depth-count vector. The 65,536-entry cache may be cleared without changing the search, and capped or interrupted subtrees are never inserted. No terminal witness is cached. Use `DEEP_MEMO=2` with the ordinary or forked checker. On the U53 bank with the corresponding constants, ordinary root controls P0 134 and P1 1096 reproduce (1,34799,103402,16003,7,0) and (1,10265,103148,49752,19,0), with 3,354 and 11,369 cache hits respectively. This is an optional experimental accelerator, not a speed claim; no extra U54 exclusion is credited from the controls.

## Preserve the capped scheduling frontier

The [frontier planner](w7d5-54-frontier-plan.py) takes the exact uncovered gap list and independently audited new interval rows, subtracts only those verified completed rows, then retains earlier cut boundaries and bisects prior capped intervals as scheduling hints. It checks the full remaining offset total exactly. This avoids repeatedly coalescing incomplete intervals into a huge slice at the next bounded run. A hint never credits an exclusion, and the ordinary literal interval auditor and merger are unchanged. The first bounded replay used the optional depth-two memo; the second replay focused on small outstanding cuts and used the original exact checker, yielding substantially more complete intervals.

The [same-bank benchmark patch](w7d5-deepmemo-bench.patch) and [eight trial records](w7d5-deepmemo-bench.txt) reproduce previously audited U54 P0 root496 shard2 offsets [1984453,2050602) and P1 root3352 shard28 across alternating baseline/memo/memo/baseline runs. Every exact depth vector agrees. P0 baseline times 7.79/7.48 seconds versus memo 8.36/11.08; P1 baseline 5.81/3.69 versus memo 3.87/2.72. Concurrent compute and cache warming mean these are not isolated timing benchmarks; the memo has mixed performance, not a general speedup. Keep baseline available and use smaller cut scheduling before increasing budgets.

An additional [same-bank early memo experiment](w7d5-earlymemo-bench.txt) moved the exact cache key to depth four (two occupied blocks). Both previous U54 control vectors still match, but only zero of 1,107 and three of 21,232 lookups hit. This is not promising evidence for early-state reuse; the ordinary replay remains the default. Concurrent wall times are not isolated benchmark results.
