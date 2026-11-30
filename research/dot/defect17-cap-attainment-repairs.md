# One-row repairs of forbidden zero-link packs

This is a mixed cost-137 census result, separate from the ten-link single-sequence search. The unrestricted 5,901–5,905 interval is unchanged.

For each of the [45 original packing rules](defect17-cap-attainment.md), reduce one constituent's row cap by one while keeping its holes fixed. Repeat for every distinct weight in the multiset. For weights 8, 10, 12, 14, and 16, the normalized catalogue sizes at cap and one below cap are 3/7, 2/7, 5/10, 3/8, and 3/13 respectively.

Sort types by ascending catalogue size, then descending weight. Anchor each possible first template at identity, then try every relabeling of each later template compatible with the anchor. Disjoint circular classes are required, but phases and attachments are not. Independent bit masks and literal class marks agree on all 102 substitutions and 31,267,328 attempted placements per mode. Only eight substitutions allow a relaxed pack:

| Group | Weight that can take the sole row loss |
|---|---|
| 16+12+12 | 16 |
| 16+12+10 | 16 |
| 16+12+8 | 16 |
| 16+10+10 | 16 |
| 16+10+8 | 16 |
| 16+8+8 | 16 or 8 |
| 14+12+10 | 12 |

The other 38 groups must lose at least two rows. A positive result in the relaxed test does not show the actual sequence can use the repair.

In each occurrence of a forbidden multiset, let A denote the allowed indices for a sole row loss, and let d be the nonnegative integer deficits from row caps. Twice the total deficit on A plus the total deficit outside A must be at least two. For the minimum combined deficit over all applicable inequalities, choose a violated inequality and branch on increasing any index in its support. Every feasible extension must increase at least one such index. Deficits need not exceed two because coefficients in the support are positive integers and the right-hand side is two. Keep the smaller of the inherited bound and the net cap sum less the computed minimum.

The refined census changes [322579, 514867, 245665, 24081] to [322475, 514556, 245346, 23955]. It removes **860 more relaxed profiles**, 839 at weight at least 91. The original repair observations and the census counts were each independently replayed.

```sh
node research/dot/verify-defect17-cap-attainment-repairs.js capD.txt capD_r.txt
```

Append `rules-only` to check the substitutions without running the census.
