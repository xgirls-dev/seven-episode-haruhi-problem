# Complete raw score 30 exclusion for two low-score short donors

This is the final raw-score branch of the pinned [two-short-cycle family](two-low-short-tight-2429.md), with one simple saved path, two exceptional short cycles of scores 1–3, and only ordinary period-six cycles otherwise. The complete result excludes this construction family at 5,904 plays or fewer. It does **not** exclude 5,904 in the unrestricted problem.

At raw score 30, the identity `S=T−6r=24+6D+5U` gives r=0 or 1, D=1−r and U=0. Rank requires D≥K−1, where K counts connected anchors. Thus r+K≤2. If every contact were already a circular-class contact, three pieces would need r+K≥3: each class touching t pieces can supply at most t−1 links. Some contact must therefore be an exact common repeated-letter six-state **without** a common circular class between those two pieces. Call this a hub-only contact. It can join the two donors, or the path and a donor. The verifier handles both possibilities.

## Two donors with a hub-only contact

The [relative-placement census](two-low-short-hub-overlaps.md) allows hub-only contacts only for donor scores 1+1, 1+2 and 1+3, with respectively 20, 14 and 6 relative placements. Fixing one donor first loses no cases because the first donor's labels can be undone on both donors together. Each listed relative placement is directly checked for a real matching repeated state and disjoint circular-class sets.

Against compatible paths of scores 26, 27 and 28, the checker tried every simultaneous relabeling of the appropriate relative pair. All 42,708,960 trials have at least two class incidences in common with the path. None can satisfy r≤1.

## The path and a donor with a hub-only contact

The [earlier complete hub scan](two-low-short-tight-2429.md) gives no path/donor hub-only attachments at path/donor scores (25,2), (25,3), (26,1), (26,2) or (27,1). With the donor census this also excludes all score-25 paths with donors 2+3 and score-26 paths with donors 2+2.

The remaining path-side modes are checked individually. Hub equality fixes a partial label map; all extensions are tried. A first donor must avoid every class of the path. For each surviving first placement, **all** second donor relabelings are checked, including a second donor that does not directly meet the joined path/first-donor anchor. Anchor compatibility distinguishes the separate second donor at zero overlap from a merged anchor. At rank slack 0 or 1, a line must have at least 6−e different projected endpoints. Every uncovered vertex and every anchor must touch an eligible line.

| Path score | First donor score | Paths | First placements tested | First placements passing hub and disjointness | Second placements tested | Distinct quotients after required-class filter | Available quotients |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 24 | 3 | 8,817 | 297,109,004 | 12 | 3,326,400 | 149 | 0 |
| 26 | 3 | 496 | 18,393,686 | 0 | 0 | 0 | 0 |
| 27 | 2 | 247 | 9,817,047 | 0 | 0 | 0 | 0 |
| 28 | 1 | 102 | 18,851,760 | 0 | 0 | 0 | 0 |

The only twelve first placements came from score-24 paths. Their 149 candidate quotients all fail ordinary line availability. No pair or exact rank search capped.

This closes all 28,059,959 normalized path/two-shape choices at raw 30. With the score cutoff and completed [raw 24/29](two-low-short-tight-2429.md), [raw 34](two-low-short-tight-34.md), [raw 35](two-low-short-hub-overlaps.md) and [raw 36](two-low-short-raw36.md) cases, all **927,850,950** normalized path/two-shape choices of two pinned low-score short donors are excluded, including their legal relabelings. This does not cover paths outside the pinned collection, higher-score donors, or three or more exceptional cycles.

```sh
node research/dot/verify-two-low-short-raw30.js all
```

Use `relative` or `direct` to replay a single route. Input digests and relevant earlier certificates are checked.
