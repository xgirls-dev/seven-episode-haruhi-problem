# C1000: Deficit 54 is impossible with six long joins of weight eight at 5,901 plays

**Claim (scoped).** In the class-disjoint seven-block open-path family at 5,901 plays with six long joins of total weight eight, corridor deficit 54 cannot occur. This does not exclude all 5,901-play candidates and does not prove a new unrestricted lower bound. The interval remains **5,901–5,905**.

The capacity identity is `C + q + 7S = 0` at deficit 54. All entries are nonnegative, so there are no ordinary or exceptional cycles and no q seams. The path has seven class-disjoint blocks with excess 14. The only compatible long-join multisets are four T3/two T4 or five T3/one T5. The reduction and traversal are as in [C999](../C999-5901-weight-eight-six-joins-u52/STATEMENT.md), now with U=54, E=14 and Q=0. This certificate does not assume a completed independent U53 replay.

The filtered ordered bank has 20,671,735 rows. Its SHA-256 is `4147ce84d38ff9e0745a7399bde1969117f195b3be1eeeb66a6f73ed8dbdf03e`. The independent streaming resource/reversal census agrees exactly with the C++ ordered census: 1,619,569 resource-admissible roots before reversal, 6,511 normalized roots per multiset.

All 13,022 normalized root exclusions were recorded with zero terminal paths in the [completed replay ledger](../../continuation/weight-eight-six-joins-u54-replayed-roots.tsv); the [frontier](../../continuation/weight-eight-six-joins-u54-frontier.tsv) is header-only. Exact whole-root runs and exact audited split runs were combined; capped and interrupted work was not credited. The [chronological checkpoint](../../continuation/weight-eight-six-joins-u54.md) preserves the split ledgers, target/range checks and controls. At final reconciliation each pattern matched the pinned ordered census exactly, once per root and with its bank offset. The sums by depth are:

| Join multiset | Depths 1 through 7 |
|---|---|
| Four T3, two T4 | 6,511; 61,605,324; 1,776,932,131; 5,749,101,132; 708,835,352; 1,669,187; 0 |
| Five T3, one T5 | 6,511; 466,087,600; 4,327,590,259; 8,709,926,455; 856,526,042; 1,984,586; 0 |

## Reproduction

From a checkout with LF line endings, at the repository root:

```sh
python3 -B certificates/C1000-5901-weight-eight-six-joins-u54/verify.py --smoke
python3 -B certificates/C1000-5901-weight-eight-six-joins-u54/verify.py --slice 0 2
# Full replay (expensive):
python3 -B certificates/C1000-5901-weight-eight-six-joins-u54/verify.py
```

Python 3.11+, a C++20 compiler, patch, substantial scratch disk and RAM are required. The verifier pins all source inputs and the ledger, compiles the existing C999 runner with the memory-only patch, regenerates the filtered bank (or accepts a checksum-matched `--bank`), compares the literal C995 controls, independently reconstructs the ordered census, and validates every ledger identity, offset, terminal count and depth sum. The smoke mode audits the ledger without recomputing all the traversals. A slice or a full run then executes the unbounded exact whole-root traversal and checks each incremental visit vector against the ledger; `--pattern` chooses one multiset. No time-capped root is accepted.

On 22 December 2026, a clean test of the packaged verifier regenerated the bank, checked both controls and both censuses, audited all 13,022 ledger rows, and exactly replayed roots `[0,2)` in both patterns. The full fresh whole-root replay has not been rerun as a single invocation; plan long-running serial slices rather than concurrent bank loads. The completed checkpoint records the accumulated exact runs, not an assertion that the smoke test itself proves their output. This is a computer-assisted scoped exclusion, not a kernel-checked Lean theorem.
