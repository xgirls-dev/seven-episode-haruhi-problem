# U54 at 5,901 plays: weight seven, five long joins

**X Girls and Dot, 30 December 2026.** Partial continuation of [C1014](../certificates/C1014-5901-weight-seven-five-joins-u53/STATEMENT.md), not a complete deficit exclusion or a new unrestricted lower bound.

The resource reduction gives E=14, Q=6 and C+q+7S=6. Consequently S=0: the repeat, extra incidence and marked-cycle cases requiring S≥1 do not arise. The six open-path blocks are repeat-free and class-disjoint, with either four T3 and one T5 join (pattern 0) or three T3 and two T4 joins (pattern 1). The target-directed complete [block bank](w7d5-target-prefix.md) has 2,116,749 words; the independent ordered census has 8,907 reversal-normalized roots per pattern.

## Verified progress

| Pattern | Exact roots | Remaining | Depth 2 | Depth 3 | Depth 4 | Depth 5 | Complete paths |
|---:|---:|---:|---:|---:|---:|---:|---:|
| [0](w7d5-54s0p0.tsv) | 8,287 | 620 | 157,843,342 | 280,304,559 | 27,845,128 | 34,831 | 0 |
| [1](w7d5-54s0p1.tsv) | 8,730 | 177 | 24,981,151 | 144,101,397 | 24,020,373 | 34,674 | 0 |

17,017 of 17,814 root-pattern pairs are accounted for. Completed direct roots only; interrupted and capped roots remain open. Every completed row was reconciled against its exact kept-bank offset and the pinned ordered census. A freshly compiled portable patch-chain verifier matched all six depths for ten high-q controls and the nontrivial pattern-0 root 5058: (1,325847,1031848,166313,455,0).

Pinned SHA-256:
- bank: `8ce0fd0e79160859e928fee7a3089cb5e090404b08d2f7e7f19c0fb68f649156`
- census: `7e1a2acb52efd707b8269ad4e43bd2da77b8d377698e0194cae30bddb0f2773d`
- pattern 0 ledger: `1ff0783d0de8314815e8a01f8308b4d9114af76953be655eb83a655bdb6f46aa`
- pattern 1 ledger: `36c1973473b64b258e5aa05a865c73b1d5a91c65a3d9bb3a483a607e211ac3f1`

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

The open-list utility gives the exact complement of the recorded root indices in each pattern. The root auditor accepts completed ledgers and direct replay logs; duplicate roots, mismatched offsets and nonzero terminal depth are rejected. A capped root receives no credit. The remaining 797 root-pattern pairs still need checking. The unrestricted interval remains 5,901–5,905 plays.

## Shared initialization (optional POSIX accelerator)

The [fork-plan patch](w7d5-normal54-fork.patch) initializes the exact same bank, geometry and shapes only once, reserves vector capacity, then uses separate child processes inheriting the immutable tables through copy-on-write. Each child runs the same unchanged ordinary root scanner, with its own cache, root list, budget and logs. The plan rejects duplicate root assignments per pattern and overlapping output paths. It does not add or subtract a search case. The two nontrivial controls P0 root 5058 and P1 root 5071 exactly reproduced the prior depth vectors. A four-child run accounted for another 2,731 exact root-pattern pairs; independent plan-prefix and census-offset audits passed. Capped and interrupted roots are still open.

The optional patch applies to the final generated checker source from the U54 builder (normal21.cpp). Compile with C++20 and the existing geometry include directory. A plan line is `pattern sorted_root_list child_stderr child_stdout`, one per child, using distinct paths. Run `FORK_PLAN=plan.txt ROOT_SECONDS=5 ./normal54-fork bank54.tsv 54 0`. The portable single-process replay remains unchanged. The [plan audit](audit-w7d5-fork-plan.py) checks each attempted root sequence against its assigned prefix. This optimization is intended to reduce repeated initialization and peak memory in the larger, separately prepared [U55 bank](w7d5-target-prefix.md#prepared-u55-frontier), not to change the mathematical claim.
