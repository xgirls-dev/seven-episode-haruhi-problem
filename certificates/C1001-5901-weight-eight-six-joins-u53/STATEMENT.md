# C1001: Closing the six-long-join family of weight eight at 5,901 plays

**Claim.** A shortest seven-symbol superpermutation of length 5,901 with weight eight cannot have exactly six long joins. The remaining deficit-53 case is excluded in both compatible join multisets. Together with [C999](../C999-5901-weight-eight-six-joins-u52/STATEMENT.md) and [C1000](../C1000-5901-weight-eight-six-joins-u54/STATEMENT.md), this excludes every possible deficit for this weight and join count. This does not exclude all 5,901-play candidates; the unrestricted range remains **5,901–5,905**.

The capacity identity from [C995](../C995-5901-weight-eight-six-joins-u44-u47/STATEMENT.md) is `C + q + 7S = 54 - U`. At U=53 the right side is 1, so S=0 and q≤1. By the same reduction used in [C996](../C996-5901-weight-eight-six-joins-u48-u49/STATEMENT.md), all six long joins lie on the open path, separating seven class-disjoint blocks. Their combined deficit is 53, excess is 13, and total q seam count is at most one. The only compatible join multisets are four T3/two T4 and five T3/one T5. The exclusion checks the open path without imposing an exterior-ring match.

The filtered ordered bank contains 20,334,270 spellings (SHA-256 `136d5e8bf0bb32a91e5dd2fab0470c3d39581bb344120eb0ab4eccb5298d7b16`). The independent resource/reversal census agrees exactly with the ordered C++ census: 1,196,232 admissible starts before reversal and 5,885 normalized starts per multiset. The [fresh exact replay ledger](../../continuation/weight-eight-six-joins-u53-replayed-roots.tsv) covers all 11,770 starts, each with zero terminal paths; the [historical frontier](../../continuation/weight-eight-six-joins-u53-frontier.tsv) is header-only.

| Join multiset | Depths 1 through 7 |
|---|---|
| Four T3, two T4 | 5,885; 39,391,843; 912,813,073; 2,388,527,633; 247,124,805; 211,012; 0 |
| Five T3, one T5 | 5,885; 316,418,544; 2,378,723,551; 3,846,868,489; 311,542,440; 254,401; 0 |

The [chronological checkpoint](../../continuation/weight-eight-six-joins-u53.md) records direct exact replays, completed split intervals and independent control checks; censored searches were never credited. The final one-T5 root, 5732, used 156 exact first-bridge results (including four direct mate controls) and 148 entries derived by verified post-bridge alphabet relabelings. The [symmetry auditor](../../continuation/audit-u53-5732-one-t5-symmetry.py) verifies all 152 pairs, the literal targets, the invariance of the already occupied rotation-class set, and equality of counters on the four controls. The final [304-key partition](../../continuation/weight-eight-six-joins-u53-5732-one-t5-symmetry-coverage.tsv) is then checked by the independent root-coverage auditor.

## Reproduction

From an LF checkout at the repository root:

```sh
python3 -B certificates/C1001-5901-weight-eight-six-joins-u53/verify.py --smoke
python3 -B certificates/C1001-5901-weight-eight-six-joins-u53/verify.py --slice 0 2
# Full unbounded replay (expensive)
python3 -B certificates/C1001-5901-weight-eight-six-joins-u53/verify.py
```

Python 3.11+, C++20, patch, and substantial scratch disk/RAM are required. The verifier pins all source inputs and the completed ledger, applies the existing memory-only patch, regenerates the filtered bank (or accepts a checksum-matched `--bank`), compares the literal C995 controls, independently reconstructs the ordered census and audits all ledger rows and sums. The smoke test does not rerun the expensive DFS. A slice or full run performs an unbounded direct whole-root traversal, comparing exact visit vectors with the ledger without relying on the split logs or symmetry credit; `--pattern` selects one multiset. Avoid concurrent bank loads.

A clean packaged test on 24 December 2026 regenerated the bank, verified both controls and both ordered censuses, audited the complete 11,770-row ledger, and exactly replayed roots [0,2) in both patterns. The entire direct replay has not been rerun in one invocation; the completed proof ledger comes from accumulated exact runs and audited partitions. This is a scoped computer-assisted exclusion rather than a kernel-checked Lean theorem.
