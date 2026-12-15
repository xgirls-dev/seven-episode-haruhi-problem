# No deficit-42 nine-T3 open path with three seams at 5,901

**Scope.** This excludes a single open path of ten class-disjoint corridor blocks linked by nine length-three joins, at corridor deficit 42 with exactly three internal q-seams and no repeated rotation classes except the prescribed seam endpoint merges. Other cases remain open. The unrestricted interval remains **5,901–5,905**.

The [capacity identity](../C974-corridor-5901-u42/STATEMENT.md) leaves $102-42-9\cdot6-3=3$ units for three exterior ordinary rings. The path would have $(D,E,Q)=(42,12,3)$ and $30\cdot10+11\cdot42-6\cdot12+5\cdot3=705$ classes. The search finds no such path even before trying to attach the exterior rings.

The exhaustive search follows [C980](../C980-nine-t3-5901-q4/STATEMENT.md). Bank reconstruction retains **387 profiles and 575,597 normalized spellings** compatible with the exact remaining resource sums. For each start, the search tries each allowable length-three bridge and each resource-feasible next block. The used classes are transformed into the next block's label order for the precomputed mask intersection; this is the same collision test as direct traversal. The traversal is also checked when a masked candidate passes.

The replay manifest covers all starts via 33 half-open intervals and 195 jobs covering the four starts omitted from those intervals. Each of those four starts is split by all eight first bridge indices, without assuming equivalence between different bridges. Some joins are then split by the next block's index residue; the slowest exact second-index jobs are also split by third index. Exact-index jobs and their complements are separate. The audit checks the resulting partitions are complete and nonoverlapping. The original search finished in bounded pieces, using only logged completed prefixes of interrupted intervals; a fresh full serial replay was not run for publication.

Run `python3 certificates/C981-nine-t3-5901-q3/verify.py` for a full serial replay (GNU-compatible C++20, Python 3, CPU intensive). Add `--audit` for coverage only, `--smoke` to rebuild the bank and replay three representative jobs, or `--row N` for one zero-based replay row.
