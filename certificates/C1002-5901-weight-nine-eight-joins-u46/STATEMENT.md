# C1002: Deficit 46 is impossible with eight long joins of weight nine at 5,901 plays

**Claim.** A shortest seven-symbol superpermutation of length 5,901 with eight long joins of total weight nine must have corridor deficit at least 47. The joins are seven T3 and one T4. [C990](../C990-5901-weight-nine-eight-joins-u45/STATEMENT.md) excludes deficits at most 45 in this family. This is a scoped exclusion, not an improved unrestricted lower bound. The overall interval remains 5,901–5,905.

At U=46 the capacity identity is C+q+7S=48−U=2. Thus S=0; all eight long joins lie on the open path and separate nine class-disjoint blocks having total excess 11, exact deficit 46, and at most two q seams. The reduction, intermediate-window requirement and reversal normalization are as in [C987](../C987-5901-weight-nine-eight-joins/STATEMENT.md). We test necessary open-path conditions before matching any exterior rings.

The complete cap-eleven bank contains 3,641,065 spellings; filtering leaves 3,389,801. Independent C++ and Python census constructions agree on 1,596,516 admissible starts before reversal and 4,673 normalized starts in exact order. The [completed replay ledger](../../continuation/weight-nine-eight-joins-u46-replayed-roots.tsv) contains all 4,673 starts, each with zero terminal paths. Its summed visit counts at depths 1–9 are:

`4673 71764485 593828784 1877605094 3355288279 3401696736 557639989 881437 0`

Only exact completed search subtrees are credited. The [chronological checkpoint](../../continuation/weight-nine-eight-joins-u46.md) documents direct runs, completed partition checks, and censored attempts. The last root, 4476 (bank offset 3193864), required nested first-, second-, third-, and fourth-bridge partitions. The [normalized-mask equivalence auditor](../../continuation/audit-weight-nine-eight-joins-u46-root4476-equivalence.py) independently reconstructs the occupied rotation classes and literal bridge targets. Within a fixed join weight, normalizing these masks by the target permutation gives 26 pairs. The bijection preserves class disjointness, resource profile, rank cap and all continuation moves. It expands the [34 direct or partition-derived first-key rows](../../continuation/weight-nine-eight-joins-u46-4476-first-coverage.tsv) to all 52 keys, with matching counters wherever both twins were checked. Two representative second-bank sweeps were completed as disjoint exact intervals with nested partition ledgers. The [independent root auditor](../../continuation/audit-weight-nine-eight-joins-u46-direct-root.py) verified the complete expanded first-key ledger and representative second totals against the pinned census. The full root ledger reconciles with both independent censuses.

## Reproduction

From an LF checkout at the repository root:

```sh
python3 -B certificates/C1002-5901-weight-nine-eight-joins-u46/verify.py --smoke
python3 -B certificates/C1002-5901-weight-nine-eight-joins-u46/verify.py --slice 0 2
# Full uncapped direct replay (expensive):
python3 -B certificates/C1002-5901-weight-nine-eight-joins-u46/verify.py
```

Python 3.11+ and C++20 are required. The verifier pins source inputs and the completed ledger, compiles the unmodified C990 search, regenerates the bank (or accepts a checksum-matched `--bank`), reruns the C985 literal control, independently reconstructs the ordered census, and checks the entire ledger and totals. Smoke mode does not rerun the expensive DFS. A slice or full run independently recomputes complete whole-root visit vectors without depending on split logs or equivalence credit.

A clean packaged run on 24 December 2026 regenerated the cap-eleven bank, passed the literal control, reconciled all 4,673 ledger records with both censuses, and exactly replayed roots [0,2). The complete direct run has not been rerun in one invocation; the proof ledger is assembled from exact searches and checked partitions. This is a scoped computer-assisted exclusion, not a kernel-checked Lean theorem. U47 and U48 remain open in this family.
