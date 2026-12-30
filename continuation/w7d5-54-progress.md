# U54 at 5,901 plays: weight seven, five long joins

**X Girls and Dot, 30 December 2026.** Partial continuation of [C1014](../certificates/C1014-5901-weight-seven-five-joins-u53/STATEMENT.md), not a complete deficit exclusion or a new unrestricted lower bound.

The resource reduction gives E=14, Q=6 and C+q+7S=6. Consequently S=0: the repeat, extra incidence and marked-cycle cases requiring S≥1 do not arise. The six open-path blocks are repeat-free and class-disjoint, with either four T3 and one T5 join (pattern 0) or three T3 and two T4 joins (pattern 1). The target-directed complete [block bank](w7d5-target-prefix.md) has 2,116,749 words; the independent ordered census has 8,907 reversal-normalized roots per pattern.

## Verified progress

| Pattern | Exact roots | Remaining | Depth 2 | Depth 3 | Depth 4 | Depth 5 | Complete paths |
|---:|---:|---:|---:|---:|---:|---:|---:|
| [0](w7d5-54s0p0.tsv) | 8,722 | 185 | 186,671,543 | 356,731,253 | 35,873,698 | 43,842 | 0 |
| [1](w7d5-54s0p1.tsv) | 8,773 | 134 | 26,050,669 | 155,900,240 | 26,909,874 | 41,853 | 0 |

17,495 of 17,814 root-pattern pairs are accounted for. Completed direct roots or complete audited first-target partitions only; interrupted and capped roots remain open. Every completed row was reconciled against its exact kept-bank offset and the pinned ordered census. A freshly compiled portable patch-chain verifier matched all six depths for ten high-q controls and the nontrivial pattern-0 root 5058: (1,325847,1031848,166313,455,0).

Pinned SHA-256:
- bank: `8ce0fd0e79160859e928fee7a3089cb5e090404b08d2f7e7f19c0fb68f649156`
- census: `7e1a2acb52efd707b8269ad4e43bd2da77b8d377698e0194cae30bddb0f2773d`
- pattern 0 ledger: `7db012574b7ed446efe578d90d282810ddb7dd59d428497f1d3dc5866c13f374`
- pattern 1 ledger: `7381f5c4999f02669651612285ff549b9e835c1ab866e1d52637d5e56a7a1e24`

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

The open-list utility gives the exact complement of the recorded root indices in each pattern. The root auditor accepts completed ledgers and direct replay logs; duplicate roots, mismatched offsets and nonzero terminal depth are rejected. A capped root receives no credit. The remaining 319 root-pattern pairs still need checking. The unrestricted interval remains 5,901–5,905 plays.

## Shared initialization (optional POSIX accelerator)

The [fork-plan patch](w7d5-normal54-fork.patch) initializes the exact same bank, geometry and shapes only once, reserves vector capacity, then uses separate child processes inheriting the immutable tables through copy-on-write. Each child runs the same unchanged ordinary root scanner, with its own cache, root list, budget and logs. The plan rejects duplicate root assignments per pattern and overlapping output paths. It does not add or subtract a search case. The two nontrivial controls P0 root 5058 and P1 root 5071 exactly reproduced the prior depth vectors. A four-child run accounted for another 2,731 exact root-pattern pairs; independent plan-prefix and census-offset audits passed. Capped and interrupted roots are still open.

The optional patch applies to the final generated checker source from the U54 builder (normal21.cpp). Compile with C++20 and the existing geometry include directory. A plan line is `pattern sorted_root_list child_stderr child_stdout`, one per child, using distinct paths. Run `FORK_PLAN=plan.txt ROOT_SECONDS=5 ./normal54-fork bank54.tsv 54 0`. The portable single-process replay remains unchanged. The [plan audit](audit-w7d5-fork-plan.py) checks each attempted root sequence against its assigned prefix. This optimization is intended to reduce repeated initialization and peak memory in the larger, separately prepared [U55 bank](w7d5-target-prefix.md#prepared-u55-frontier), not to change the mathematical claim.

## First-target partition for difficult roots

A root's possible first long joins are reconstructed literally, using the six-symbol overlap and no intervening good window. If the target rotation class is already in the root's mask, the original search skips it, giving shard depths (1,0,0,0,0,0). Otherwise two targets of the same join length with identical normalized used-class masks have identical future resources, rank restriction and continuation counts under relabeling. The [independent geometry](w7d5_54_first_geometry.py) enumerates every sorted target, and [plan generator](w7d5-54-shard-plan.py) selects one literal representative per unblocked group. [Child logs](audit-w7d5-54-shard-plan.py) are checked against the exact plan order and reconstructed target. [Merger](merge-w7d5-54-shards.py) fills only analytically blocked or exactly equivalent targets and emits a whole root only when every target is covered. The POSIX [shard-plan patch](w7d5-normal54-fork-shard.patch), applied after the fork patch, shares immutable initialization and dispatches independent FIRST_PLAN lists via FORK_SHARD_PLAN. The ordinary portable solver remains available.

Controls P0 root 40 (175 literal representatives, 129 exact equivalent targets) and P1 root 5071 (48 literal, four blocked) reproduced the full direct depth vectors exactly. In the current continuation:

| Pattern | Selected roots | Literal shards | Covered choices | All choices | Whole roots closed |
|---:|---:|---:|---:|---:|---:|
| [0](w7d5-54s0p0-shards.tsv) | 40 | 7,816 | 8,247 | 12,160 | 2 |
| [1](w7d5-54s0p1-shards.tsv) | 141 | 935 | 1,997 | 7,332 | 7 |

The shard ledgers contain only completed literal searches. Their SHA-256 digests are `36616bc6c1617febac13d76a87e3022d2ab788b101954dfcd7cbc60ec423c653` (P0), `38bf9035bf8b7554755898edc8ecd7fccbc90db0a24ea9acd019cfdcebfcecdb` (P1). All whole-root exclusions are included in the main root ledgers; do not count the partial choices as additional roots. Remaining literal representative plans can be reconstructed by running:

```sh
python3 -B continuation/merge-w7d5-54-shards.py 0 /tmp/u54/census54s0.txt continuation/w7d5-54s0p0-shard-roots.txt /tmp/u54/p0 continuation/w7d5-54s0p0-shards.tsv
python3 -B continuation/merge-w7d5-54-shards.py 1 /tmp/u54/census54s0.txt continuation/w7d5-54s0p1-shard-roots.txt /tmp/u54/p1 continuation/w7d5-54s0p1-shards.tsv
```

There are 3,778 remaining representatives among the selected P0 roots and 5,311 among selected P1 roots; additional unselected P0 roots still need their first-target partition. This is not a full U54 certificate.
