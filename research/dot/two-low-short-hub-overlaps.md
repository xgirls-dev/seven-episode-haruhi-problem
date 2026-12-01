# Low-score donor hub overlaps and complete raw score 35 exclusion

Two pieces may join directly by a common circular class or a common repeated-letter six-state. A **hub-only contact** is a common repeated state between pieces that share no circular class. For the pinned low-score short donors, no hub-only contact exists between a score-two and score-three circle, between two score-three circles, or between two score-two circles.

## Relative-placement census

Fix the first normalized shape. This loses no comparisons, since its actual relabeling can be undone simultaneously on the two circles. For each second shape, choose a matching repeated-state equality pattern and enumerate every full relabeling extending it. Score groups of the unordered shape pair are counted only once by using normalized shape indices in ascending order. When the shapes are equal, all relative relabelings are still allowed. Repeated hits at different hubs are deduplicated by the exact second shape and full relative relabeling. At least one minimum witness in each score pair is rebuilt as an actual spelled circle and checked by direct intersection.

| Two donor scores | Relative shape/relabel placements at a common hub | Minimum common circular classes |
| --- | ---: | ---: |
| 1+1 | 6,502,976 | 0 |
| 1+2 | 2,838,246 | 0 |
| 1+3 | 2,702,740 | 0 |
| 2+2 | 315,087 | 2 |
| 2+3 | 589,406 | 1 |
| 3+3 | 282,721 | 1 |

The score-one exceptions matter: the no-hub-only conclusion must not be generalized to all short donors.

## Exclude every raw-score 35 assembly in the two-short-cycle family

For three pieces, if all contacts are already class contacts, let K be the number of anchors after these contacts are merged. A circular class present in t pieces can supply its connections using t−1 links. Summing gives exactly the repeated incidence count r; making K connected components out of three pieces requires at least 3−K such links. Hence `r+K ≥ 3`.

The [raw-score identity](two-low-short-tight-2429.md) gives only r=0 or 1 at raw 35, with D=1−r and one unused play. The necessary rank condition D≥K−1 then demands `r+K ≤ 2`. This contradicts the absence of hub-only contacts.

The remaining raw-score 35 case before this argument used a score-30 path and score 2+3 donors. The [complete raw-34 verifier](two-low-short-tight-34.md) already tested every possible direct hub placement for both donor scores against every score-30 path. It found zero with disjoint class sets. Thus neither donor can supply a hub-only contact with the path; the census above gives none between them either. Score-29 and score-31 path cases are [separately closed](two-low-short-high-paths.md). This exhausts all 18,770,016 normalized path/two-shape choices at raw score 35, and all their possible relabelings. A raw-35 assembly, had one existed, would have had length 5,903.

## Consequence for raw 36

For raw 36 with a score-30 path and two score-three circles, hub-only contacts are likewise impossible. Here D=2−r and no plays are unused. The same lower bound r+K≥3 and required upper bound r+K≤3 force equality. Therefore every remaining rank completion is tight: `e=D−(K−1)=0`. In particular any uncovered class whose seven ordinary lines all touch the open path at least twice has to be covered by one of the donors. This is a reduction only, not a complete raw-36 exclusion.

```sh
node research/dot/verify-two-low-short-hub-overlaps.js
```

The verifier checks the short-corpus digests and its full overlap histogram. The unrestricted seven-episode minimum remains open.
