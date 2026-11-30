# Joint attainment of individually sharp zero-link caps

Scope: the mixed cost-137 census, **not** the single-sequence W102 branch and **not** a stronger numerical lower bound.

At raw zero-link weights 8, 10, 12, 14, and 16, the pinned cap bounds are 20, 24, 27, 31, and 34 rows. These maxima have 3, 2, 5, 3, and 3 normalized literal realizations. They are individually sharp, but some combinations cannot all be attained in disjoint circular permutation classes. For example, three weight-14 pieces at 31 rows each would use only 516 of the 720 classes, yet they cannot be packed together.

The checker tests 45 forbidden multisets. It fixes each possible first template at identity (valid by relabeling) and tries all 5,040 relabelings of the other templates, preserving multiplicities. It checks circular-class disjointness only, not seams, phases or order. A relaxed packing would not suffice to build a word, but failure proves incompatibility. Independently built catalogues with and without interval pruning agree. BigInt masks and explicit class marks both replay 5,344,570 attempted placements across the 45 rules, with no pack.

For every relaxed profile, form a hyperedge on its piece indices for each occurrence of a forbidden multiset. Only zero-link components at the five tested weights enter this step. A hitting set is a set of pieces meeting every hyperedge. At least its minimum possible size, d, of the actual pieces must fall below their individual caps, so their combined cap drops by at least d rows. Inherited subset limits can still be stronger: take the lesser of the old upper bound and the raw net cap sum minus d. The attachment deductions are unchanged. The verifier computes the exact hitting number by testing every relevant piece subset.

| Census slice | Before | After | Removed |
|---|---:|---:|---:|
| All retained weights | 1,108,886 | 1,107,192 | 1,694 |
| Retained weight at least 91 | 980,549 | 978,933 | 1,616 |

Of the relaxed profiles that passed the [205-cap screen](defect17-sequence-cap-overlay.md), 6,857 have hitting number one and 155 have hitting number two. Most are not eliminated by these inequalities. A surviving profile is not a candidate playlist.

```sh
node research/dot/verify-defect17-cap-attainment.js capD.txt capD_r.txt
```

The command checks the two pinned inputs, replays the 45 rules, rebuilds the cap overlay, and reproduces the old and new censuses in one pass. Append `rules-only` to skip the full census. The original joint-packing observation and manifest came from the background research pass; both the forbidden packs and the census were independently replayed before publication.
