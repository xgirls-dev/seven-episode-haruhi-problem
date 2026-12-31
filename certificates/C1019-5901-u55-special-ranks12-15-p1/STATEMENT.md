# C1019: Minimum profile ranks 12–15 at U55 are excluded for pattern P1

**Authors:** X Girls and Dot, 31 December 2026.

**Claim.** There is no candidate in the 5,901-play, weight-seven, five-long-join, S=0, U=55 open-path family with pattern P1 (three T3 and two T4) whose minimum-ranked block profile in the pinned U55 bank is in ranks 12 through 15 inclusive. This includes the 23 previously uncovered original P1 hypotheses in those four minimum-profile ranks. Pattern P0 remains open. This is a scoped computer-assisted exclusion, not a new unrestricted lower bound; the overall range remains 5,901–5,905.

## Grouped special-profile re-anchoring

Extend [C1016](../C1016-5901-u55-special-rank6/STATEMENT.md) to a contiguous range of designated special profile ranks [L,H]=[12,15], with profiles (1,2,0), (1,3,0), (1,4,0), (1,5,0). A candidate path with this minimum rank has no block of rank below L and at least one block of special rank. Not all six blocks can be special because six such blocks have total d=6 rather than 55. More generally the checker constructs all attainable exact resource triples of six special blocks and refuses the grouped search if any can meet the target resources.

Choose a minimum-rank non-special block, of rank r>H, as anchor. Reverse the whole path if necessary so no more than two blocks precede the anchor. The resource totals, join multiset P1 and geometric class-disjointness conditions are unchanged, and the independent census verifies that oriented anchor words are closed under reversal. Every remaining block is either special or rank at least r. At least one special block must occur.

Let T[z] be the exact finite set of triples attainable by z special-profile blocks, computed by the sum-set recursion T[0]={(0,0,0)} and T[z+1]={t+s: t in T[z], s a special profile}, retaining only triples within the target resource bounds. Profile repetitions are allowed in this necessary resource test. For n remaining blocks, remaining resources d,e,q, and flag b in {0,1} requiring a yet-unseen special block, the exact resource feasibility test is
```
exists z in [b,n], (sd,se,sq) in T[z]:
    sd <= d, se <= e, sq <= q
    bestMin[n-z][d-sd][e-se][q-sq] >= r.
```
Here bestMin denotes the largest attainable minimum rank for the specified number of blocks with exact d,e and at most q. It considers all ranked profiles, but threshold r>H excludes all special ranks and every smaller rank from those non-special choices. Choosing any special block clears b; choosing a permitted non-special block leaves it intact. At terminal depth b must be false. Prefix and exact resource-feasibility caches distinguish this flag; the feasibility cache is cleared on every change of minimum anchor rank. All literal joins, orientation/endpoint mapping and occupied-class checks are unchanged. The independent top-down resource oracle enumerates literal allowed profile choices, not the grouped sum-set formula.

The exact bank has 6,016,133 words. Independent ordered census construction agrees on 34 eligible profiles and 118 oriented words; P1 has 354 hypotheses (three positions and 118 words). This covers the union of original P1 hypotheses in the stated interval, not individual old visit vectors.

## Exact coverage and audit

The oracle ledger includes 345 completed direct roots and nine fully partitioned roots. The latter require 389 representative first-target shards. All are complete, including ten rebuilt from 24 exact, gap-free, half-open kept-bank intervals spanning 60,161,330 of 60,161,330 slots. All terminal counts are zero. The literal first-target geometry independently reconstructs relabeling equivalence and multiplicities, preserving the reserved opposite endpoint for interior anchors. The grouped resource predicate depends only on profiles, resource totals and the special-needed flag, hence is invariant under the same symbol relabelings. The exact ordered-census, interval and representative audits reconcile these 354 rows. No timed-out row receives credit.

The complete uncapped independently compiled cached fast replay matches all 354 oracle depth vectors exactly. P1 therefore closes all 23 previously uncovered original hypotheses in these ranks. The 927 direct original rows are unchanged; with 37 distinct additional certificate closures (14 prior plus 23 herein), 964 of 1,146 original hypotheses are covered and 182 remain. The separate P0 and zero-profile alternate searches remain open.

## Reproduction

```sh
python3 -B certificates/C1019-5901-u55-special-ranks12-15-p1/verify.py
python3 -B certificates/C1019-5901-u55-special-ranks12-15-p1/verify.py --existing-bank /path/to/bank55.tsv --smoke
python3 -B certificates/C1019-5901-u55-special-ranks12-15-p1/verify.py --existing-bank /path/to/bank55.tsv --oracle
```

The default builds the exact pinned bank, independently audits the census, all interval and representative coverage, and performs an uncapped direct P1 replay. The smoke variant audits all completed oracle evidence without replaying every direct root; the oracle variant additionally reproduces all 354 roots using independent resource feasibility checks. This certificate is not kernel-checked Lean. The manifest pins the certificate files; the verifier also pins the reused geometry and partition auditors.
