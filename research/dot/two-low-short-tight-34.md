# Raw score 34 with two low-score short cycles

This is the raw-score 34 branch of the pinned [two-short-cycle construction](two-low-short-tight-2429.md): one saved simple open path, two exceptional short circles of scores 1–3, and only ordinary period-six circles otherwise. Its score equation is `S = T−6r = 24+6D+5U`. At raw T=34, the only possible choice is no duplicate class incidence (r=0), tight class rank (D=0), and exactly two unused plays (U=2). Any such construction would therefore have length 5,902. In particular it must connect all three pieces by shared repeated-letter six-states, with no common circular class between any pair.

Some donor must touch the path by a shared state. The verifier checks every relabeling of every shape which can be that first donor, using the repeated-state index and complete extensions of partial letter bijections described [in the earlier raw branch](two-low-short-tight-2429.md). It stops the candidate at the first shared circular class. That loss cannot be repaired by a subsequent attachment. Repetitions of a normalized donor shape are permitted at the input level; no assumption excludes distinct placements of that same shape.

| Path score | Distinct paths | Compatible donor score pairs |
| ---: | ---: | --- |
| 28 | 102 | 3+3 |
| 29 | 37 | 2+3 |
| 30 | 6,415 | 1+3 or 2+2 |
| 31 | 1 | 1+2 |

All 6,555 compatible paths and 85,666,448 normalized path/two-shape choices are covered. Across the allowed first-donor scores, there are 1,869,531,239 distinct path/score/donor/relabel placements at an actual shared repeated state. Every one shares a circular class with the open path. No first donor survives, so no second-stage or ordinary completion search is necessary. The complete check hit no cap.

```sh
node research/dot/verify-two-low-short-tight-34.js
```

The raw scores 30, 35 and 36 remain outside this full raw-34 analysis. Some high-path-score slices of 35 and 36 are separately excluded in [the companion check](two-low-short-high-paths.md). The unrestricted seven-episode minimum is still open.
