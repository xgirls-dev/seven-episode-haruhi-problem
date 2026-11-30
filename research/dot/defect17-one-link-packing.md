# Mixed packing with one-link pieces

This adds one-link components to the [mixed-profile packing screen](defect17-cap-attainment-directed-repairs.md). It is independent of the ten-link single-sequence search. The unrestricted interval remains 5,901–5,905.

## Exact catalogue

A one-link piece has exactly one weight-four seam. Cut there. Enumerate every ordered split of its holes and rows into two literal zero-link pieces, within each half's pinned cap. Normalize the left half at identity. For every pair of halves, try all 24 exact successors of the left exit, relabel the right half, and reject circular-class collisions. Every admissible one-link piece has such a cut. Matching physical class footprints can be deduplicated for this overlap-only test.

For each hole count 0 through 28, the row target is the smaller of the pinned one-link cap and the independently propagated cap. The checker reproduces both the literal splice count and the deduplicated footprint count at every hole count.

## Capped pairs

Use the capped one-link catalogues with at least four holes and at most 30 distinct footprints. Test each against the capped zero-link catalogues for holes 4 through 32 and 34 through 36, and test unordered pairs of the selected one-link catalogues. Limit the candidate scope to products of at most 350 footprints and at most 720 total circular classes at the two caps. There are 606 cross-link and 190 two-one-link pair types in scope.

For each template combination, anchor the smaller catalogue's template at identity, retaining input orientation on a tie. Try all relative relabelings. Stop positive pairs on the first disjoint placement; that relaxed placement does not establish actual attachments or a sequence. Independently replay every negative pair by filtering a live set of relative relabelings class by class. The two methods agree on 462 forbidden pair types and 35,386 negative footprint combinations. The manifest fingerprint is `d76af249`.

## Mixed census

Each excluded pair requires at least one lost row when both components have the exact tested link counts and caps. One-link types are indexed by holes, with raw weight h+6 and value at cap R−h−5. Keep the existing zero-link pair, triple, directed and other repair rules. The same integer deficit search combines all these inequalities with inherited bounds.

| Screen | Four relaxed-profile counts | At retained weight at least 91 |
|---|---|---|
| Directed zero-link baseline | 315276, 496232, 228635, 19010 | 272803, 437276, 209018, 19010 |
| Add one-link pairs | 308381, 481467, 217867, 16590 | 267409, 425662, 199848, 16590 |

This excludes **34,848 additional relaxed mixed profiles**, including 28,598 at retained weight at least 91.

```sh
node research/dot/verify-defect17-one-link-packing.js capD.txt capD_r.txt
```

Append `rules-only` to skip the two census passes.
