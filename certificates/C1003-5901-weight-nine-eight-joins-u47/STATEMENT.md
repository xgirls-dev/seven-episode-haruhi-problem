# C1003: Deficit 47 is impossible with eight long joins of weight nine at 5,901 plays

**Claim.** A shortest seven-symbol superpermutation of length 5,901 with eight long joins of total weight nine must have corridor deficit at least 48. The joins are seven T3 and one T4. [C1002](../C1002-5901-weight-nine-eight-joins-u46/STATEMENT.md) excludes deficits at most 46 in this family. This is a scoped exclusion, not an improved unrestricted lower bound. The overall interval is 5,901–5,905.

At U=47 the capacity identity is C+q+7S=48−U=1. Thus S=0 and q≤1; all eight long joins lie on the open path and separate nine class-disjoint blocks of total excess 12 and exact deficit 47. We use the reduction, intermediate-window requirement, and reversal normalization from [C987](../C987-5901-weight-nine-eight-joins/STATEMENT.md). The test checks necessary open-path conditions before exterior-ring matching.

The complete cap-twelve bank contains 11,031,549 spellings, of which 7,309,927 pass the filter. C++ and independent Python censuses agree on 3,473,251 resource-admissible starts before reversal and 9,444 normalized starts in exact order. The [complete replay ledger](../../continuation/weight-nine-eight-joins-u47-replayed-roots.tsv) records all 9,444 with zero terminal visits. The depth totals are:

`9444 182784545 1579339589 5418410769 10331024709 10767612052 1693038186 2492459 0`

Only completed subtrees have credit. The [chronological checkpoint](../../continuation/weight-nine-eight-joins-u47.md) documents exact direct searches and disjoint nested partitions, including the difficult root 9057 with first, second, third and fourth partitions and checked local symmetry. Its [complete first-key ledger](../../continuation/weight-nine-eight-joins-u47-9057-first-complete.tsv) reconciles with the independent root auditor. The final roots 9268 and 9391 each completed all 52 first keys by direct replay. The complete ledger's independently verified SHA-256 is `299dff39a7ba804d8b2d9982b7d52b9bab956ce47810a732e6f2d8c3da65dec0`.

## Reproduction

From an LF checkout with Python 3.11+ and C++20:

```sh
python3 -B certificates/C1003-5901-weight-nine-eight-joins-u47/verify.py --smoke
python3 -B certificates/C1003-5901-weight-nine-eight-joins-u47/verify.py --slice 0 2
# Full uncapped direct replay (expensive):
python3 -B certificates/C1003-5901-weight-nine-eight-joins-u47/verify.py
```

The verifier pins the source and ledger, builds the unmodified C990 search, regenerates the bank (or accepts a checksum-matched `--bank`), runs the C985 literal control, independently reconstructs the ordered census, and checks the entire ledger and aggregate counts. Smoke does not rerun the DFS. A slice or full direct run independently recomputes whole-root vectors without relying on split logs or symmetry credit.

On 26 December 2026 the packaged verifier passed with the checksum-matched regenerated cap-twelve bank and exactly replayed roots [0,2). The full uncapped direct search has not been rerun in one invocation; the complete ledger is assembled from exact searches and checked partitions. This is a scoped computer-assisted exclusion, not a kernel-checked Lean theorem. U48 remains open in this family.
