# U54 at 5,901 plays: weight seven, five long joins

**X Girls and Dot, 30 December 2026.** Partial continuation of [C1014](../certificates/C1014-5901-weight-seven-five-joins-u53/STATEMENT.md), not a complete deficit exclusion or a new unrestricted lower bound.

The resource reduction gives E=14, Q=6 and C+q+7S=6. Consequently S=0: the repeat, extra incidence and marked-cycle cases requiring S≥1 do not arise. The six open-path blocks are repeat-free and class-disjoint, with either four T3 and one T5 join (pattern 0) or three T3 and two T4 joins (pattern 1). The target-directed complete [block bank](w7d5-target-prefix.md) has 2,116,749 words; the independent ordered census has 8,907 reversal-normalized roots per pattern.

## Verified progress

| Pattern | Exact roots | Remaining | Depth 2 | Depth 3 | Depth 4 | Depth 5 | Complete paths |
|---:|---:|---:|---:|---:|---:|---:|---:|
| [0](w7d5-54s0p0.tsv) | 8,801 | 106 | 223,996,461 | 513,990,015 | 60,776,222 | 106,462 | 0 |
| [1](w7d5-54s0p1.tsv) | 8,883 | 24 | 37,630,286 | 315,608,792 | 67,303,779 | 156,508 | 0 |

17,684 of 17,814 root-pattern pairs are accounted for. Completed direct roots or complete audited first-target partitions only; interrupted and capped roots remain open. Every completed row was reconciled against its exact kept-bank offset and the pinned ordered census. A freshly compiled portable patch-chain verifier matched all six depths for ten high-q controls and the nontrivial pattern-0 root 5058: (1,325847,1031848,166313,455,0).

Pinned SHA-256:
- bank: `8ce0fd0e79160859e928fee7a3089cb5e090404b08d2f7e7f19c0fb68f649156`
- census: `7e1a2acb52efd707b8269ad4e43bd2da77b8d377698e0194cae30bddb0f2773d`
- pattern 0 ledger: `5365c2d71fb95f1ddba2d19ee234a2400bcca7ecc066094286c87c9bcdc2e678`
- pattern 1 ledger: `52a02eeb5191be57862599ad90d8f45078261c39f54becee49c2309b96d70610`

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

The open-list utility gives the exact complement of the recorded root indices in each pattern. The root auditor accepts completed ledgers and direct replay logs; duplicate roots, mismatched offsets and nonzero terminal depth are rejected. A capped root receives no credit. The remaining 130 root-pattern pairs still need checking. The unrestricted interval remains 5,901–5,905 plays.

## Shared initialization (optional POSIX accelerator)

The [fork-plan patch](w7d5-normal54-fork.patch) initializes the exact same bank, geometry and shapes only once, reserves vector capacity, then uses separate child processes inheriting the immutable tables through copy-on-write. Each child runs the same unchanged ordinary root scanner, with its own cache, root list, budget and logs. The plan rejects duplicate root assignments per pattern and overlapping output paths. It does not add or subtract a search case. The two nontrivial controls P0 root 5058 and P1 root 5071 exactly reproduced the prior depth vectors. A four-child run accounted for another 2,731 exact root-pattern pairs; independent plan-prefix and census-offset audits passed. Capped and interrupted roots are still open.

The optional patch applies to the final generated checker source from the U54 builder (normal21.cpp). Compile with C++20 and the existing geometry include directory. A plan line is `pattern sorted_root_list child_stderr child_stdout`, one per child, using distinct paths. Run `FORK_PLAN=plan.txt ROOT_SECONDS=5 ./normal54-fork bank54.tsv 54 0`. The portable single-process replay remains unchanged. The [plan audit](audit-w7d5-fork-plan.py) checks each attempted root sequence against its assigned prefix. This optimization is intended to reduce repeated initialization and peak memory in the larger, separately prepared [U55 bank](w7d5-target-prefix.md#prepared-u55-frontier), not to change the mathematical claim.

## First-target partition for difficult roots

A root's possible first long joins are reconstructed literally, using the six-symbol overlap and no intervening good window. If the target rotation class is already in the root's mask, the original search skips it, giving shard depths (1,0,0,0,0,0). Otherwise two targets of the same join length with identical normalized used-class masks have identical future resources, rank restriction and continuation counts under relabeling. The [independent geometry](w7d5_54_first_geometry.py) enumerates every sorted target, and [plan generator](w7d5-54-shard-plan.py) selects one literal representative per unblocked group. [Child logs](audit-w7d5-54-shard-plan.py) are checked against the exact plan order and reconstructed target. [Merger](merge-w7d5-54-shards.py) fills only analytically blocked or exactly equivalent targets and emits a whole root only when every target is covered. The POSIX [shard-plan patch](w7d5-normal54-fork-shard.patch), applied after the fork patch, shares immutable initialization and dispatches independent FIRST_PLAN lists via FORK_SHARD_PLAN. The ordinary portable solver remains available.

Controls P0 root 40 (175 literal representatives, 129 exact equivalent targets) and P1 root 5071 (48 literal, four blocked) reproduced the full direct depth vectors exactly. In the current continuation:

| Pattern | Selected roots | Literal shards | Covered choices | All choices | Whole roots closed |
|---:|---:|---:|---:|---:|---:|
| [0](w7d5-54s0p0-shards.tsv) | 156 | 40,681 | 44,896 | 47,424 | 81 |
| [1](w7d5-54s0p1-shards.tsv) | 141 | 5,891 | 6,957 | 7,332 | 117 |

The shard ledgers contain only completed representative searches, including targets reconstructed from complete exact second-block interval partitions. Their SHA-256 digests are `2d2eca0a8eb54fedfa39ff492787eed5a24c8df38e5ac6bf8405e336b7a5a66f` (P0), `a937ea62d552986f3b98f497ab94b4c2a4ad0d26b459c598f5f2f62a416a3722` (P1). All whole-root exclusions are included in the main root ledgers; do not count the partial choices as additional roots. Remaining literal representative plans can be reconstructed by running:

```sh
python3 -B continuation/merge-w7d5-54-shards.py 0 /tmp/u54/census54s0.txt continuation/w7d5-54s0p0-shard-roots.txt /tmp/u54/p0 continuation/w7d5-54s0p0-shards.tsv continuation/w7d5-54s0p0-shards-mid.tsv continuation/w7d5-54s0p0-shards-late.tsv
python3 -B continuation/merge-w7d5-54-shards.py 1 /tmp/u54/census54s0.txt continuation/w7d5-54s0p1-shard-roots.txt /tmp/u54/p1 continuation/w7d5-54s0p1-shards.tsv
```

There are 2,410 remaining representatives among the selected P0 roots and 355 among selected P1 roots; additional unselected P0 roots still need their first-target partition. This is not a full U54 certificate.

## Exact block-offset partitions for capped first targets

For a first-target representative that exceeds its search budget, split the second-block candidates by kept-bank offset. The [optional shared block-plan dispatcher](w7d5-normal54-fork-block.patch), applied after the shard-plan patch, checks disjoint assignment across children. The [interval-clipping patch](w7d5-normal54-block-clip.patch) uses the ordered resource-feasible candidate offsets to visit only the assigned interval; it retains the original exact normalized-mask intersection check and unchanged continuation recursion. The [block-plan auditor](audit-w7d5-54-block-plan.py) checks root, target and exact interval against the independent census. The [interval merger](merge-w7d5-54-blocks.py) credits a representative only if disjoint completed intervals cover every offset in [0,2,116,749). The first depth remains one; deeper counts add across intervals. In a control, P1 root 5071 first target 0 split into four intervals replicated the exact prior vector (1,7534,109887,65952,235,0).

| Pattern | Selected representatives | Completed representatives | Exact intervals | Covered offset slots | Total slots |
|---:|---:|---:|---:|---:|---:|
| [0](w7d5-54s0p0-block-intervals.tsv) | 215 | 146 | 1,546 | 350,953,792 | 455,101,035 |
| [1](w7d5-54s0p1-block-intervals.tsv) | 475 | 369 | 4,664 | 812,125,586 | 1,005,455,775 |

The offsets are index-range accounting, not counts of evaluated paths. These 515 completed first-target representatives are already included in the representative ledgers. Pinned interval ledger digests: `be761a615aa73776d0e4dd8ae205e293134476d0df45e261a3ca87a9d4a22a54` and `887bdd01e87b8fb4f891363d9272c7a6ada7fc7c9624f115a326854c38479caf`. Remaining exact intervals can be reconstructed via:

```sh
python3 -B continuation/merge-w7d5-54-blocks.py 0 /tmp/u54/census54s0.txt continuation/w7d5-54s0p0-block-targets.txt /tmp/u54/block0 continuation/w7d5-54s0p0-block-intervals.tsv
python3 -B continuation/merge-w7d5-54-blocks.py 1 /tmp/u54/census54s0.txt continuation/w7d5-54s0p1-block-targets.txt /tmp/u54/block1 continuation/w7d5-54s0p1-block-intervals.tsv
```

89 gaps in P0 and 120 in P1 remain from this block interval subset. The complete representative rows reconstructed by the merger must agree with the corresponding published shard-ledger rows. The unrestricted range remains unchanged.

The P0 representative ledger is now split into [roots below 3000](w7d5-54s0p0-shards.tsv), [3000–4499](w7d5-54s0p0-shards-mid.tsv) and [4500 or greater](w7d5-54s0p0-shards-late.tsv). SHA-256 digests respectively `2fa834454e62178c5b2e7b689eac62b22cdbe984d0d11c6d76655c9adc441b0a`, `0e2400e500882ee26757c98799e430389e93e1cf1725a5a5a666cd58d744102a`, `422912d0fd0e786f45f253021b365775627df141803d8503aa7caa6deb61b631`. Concatenating after dropping repeated headers reproduces the pinned combined digest. Pass all three to the merger.

## Balanced cuts for expensive first targets

The optional [cut-plan patch](w7d5-normal54-cut-plan.patch), applied after the block clipping patch, produces gap-free offset cuts balanced by the number of resource-feasible, root-mask-compatible second-block candidates. Input `CUT_PLAN` lines are `pattern root shard maximum_candidates` and `CUT_OUT` names the output. The output includes an advisory candidate count; the [cut audit](audit-w7d5-54-cuts.py) checks complete disjoint offset coverage. The control P1 root 5071 target 0 generated 15 cuts totaling exactly 7,534 compatible candidates, matching the direct depth-2 count. Grouping four consecutive 512-candidate cuts into at most 2,048 candidates is merely a scheduling choice, not an exclusion criterion. The completed interval ledger remains the proof evidence.

## Mixed workers and adaptive interval retries

The [mixed fork-plan patch](w7d5-normal54-fork-mixed.patch) permits one immutable bank initialization for independently audited whole-root, first-target, and block-interval jobs. A job specifies `pattern mode seconds list log out` (mode 0, 1, or 2 respectively). It rejects cross-kind overlapping assignments, duplicate jobs, and overlapping intervals. Three controls matched exact earlier vectors: P0 root40, P1 root5071 target10, and P1 root5071 target0 split into two intervals. The optional [adaptive patch](w7d5-normal54-block-adaptive.patch) bisects capped block intervals and places both children at the end of the queue; no capped interval is counted. The [adaptive auditor](audit-w7d5-54-adaptive.py) independently reconstructs that queue. A demanding P0 root602 target2 control completed 20 disjoint intervals from 39 attempts, exactly matching the direct depth vector (1,9121,1465040,133226,39,0). These are replay accelerators only; no additional root is inferred from the controls.

The independent [minimum-profile anchor census](w7d5-min-anchor.md) reduces the candidate anchors to 165 words for U54 and 191 for U55, each at three possible left lengths, without yet certifying the interior-anchor search. No anchor-path result is counted here.
