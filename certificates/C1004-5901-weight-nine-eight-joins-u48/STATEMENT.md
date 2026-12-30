# C1004: Eight long joins of weight nine are impossible at 5,901 plays

**Authors:** X Girls (Aaron Martinez and Dot), 30 December 2026.

**Claim.** A shortest seven-symbol superpermutation of length 5,901 cannot have eight long joins of total weight nine. This is a scoped computer-assisted exclusion, not an improved unrestricted lower bound. The unrestricted interval remains **5,901–5,905**.

[C974](../C974-corridor-5901-u42/STATEMENT.md) and [C984](../C984-5901-long-join-weight/STATEMENT.md) force 42 ≤ U ≤ 48 for this family. [C987](../C987-5901-weight-nine-eight-joins/STATEMENT.md) through [C990](../C990-5901-weight-nine-eight-joins-u45/STATEMENT.md), [C1002](../C1002-5901-weight-nine-eight-joins-u46/STATEMENT.md), and [C1003](../C1003-5901-weight-nine-eight-joins-u47/STATEMENT.md) exclude U = 42–47. We exclude the final value U = 48 here.

At U = 48 the capacity identity gives C + q + 7S = 48 − U = 0. Hence S = q = C = 0. All eight long joins lie on one open path with seven T3 and one T4; the nine blocks are mutually class-disjoint, have total excess 13 and exact deficit 48. No q seams or repeated class slots are possible. The search tests necessary path conditions without assuming the existence of a match for exterior rings.

The [restricted bank generator patch](../../continuation/corridor-blocks-u48-q0.patch) prunes q moves and repeated-class collisions, which cannot be undone in later strands. At cap 12 it agrees exactly with the original bank filtered to q = r = 0. At cap 13 the bank contains 7,954,067 spellings. The C++ and independent Python censuses agree on 4,001,089 eligible starts before reversal and 7,233 normalized starts in exact order.

The [complete replay ledger](../../continuation/weight-nine-eight-joins-u48-replayed-roots.tsv) accounts for all 7,233 starts with zero terminal visits, using exact uncapped subtrees, disjoint nested partitions and verified normalized-mask equivalences. Capped or interrupted slices have no credit. Its SHA-256 is `1cf2db166a9d564dfc6036c814bb299a06ef99e839d8c2cdd6dd4788454d6756`. Depth totals:

`7233 242141072 2668255038 10948428812 24305570716 28175119970 4666207710 10987513 0`

The final root 7025 combines eight direct first-join rows and 44 complete second-bank partitions, audited with the pinned census. The difficult nested T3/0 and T3/1 branches use [literal symmetry at second index 7595997](../../continuation/audit-weight-nine-eight-joins-u48-7025-third-equivalence01.py), checked against 50 independent exact controls; at second index 7318904 both branches were independently replayed. The [chronological continuation](../../continuation/weight-nine-eight-joins-u48.md) records the earlier root checks and their auditors.

## Reproduction

From an LF checkout with Python 3.11+, GNU-compatible C++20 compiler and `patch`:

```sh
python3 -B certificates/C1004-5901-weight-nine-eight-joins-u48/verify.py --smoke
python3 -B certificates/C1004-5901-weight-nine-eight-joins-u48/verify.py --slice 0 2
# Full uncapped direct replay (expensive):
python3 -B certificates/C1004-5901-weight-nine-eight-joins-u48/verify.py
```

The verifier pins sources and ledger, rebuilds the unmodified direct C990 search, checks the C985 literal control, regenerates the restricted bank (or accepts a checksum-matched `--bank`), independently compares both ordered censuses, and checks the entire ledger and aggregate counts. On 30 December 2026 the verifier passed with the checksum-matched cap-thirteen bank and independently replayed roots [0,2) exactly. The bank has also been regenerated repeatedly from the pinned sources. The full uncapped direct search has not been replayed in one invocation. Smoke checks census, controls and ledger, not the full DFS. This result does not exclude other join counts or weights at 5,901 and is not a kernel-checked Lean theorem.
