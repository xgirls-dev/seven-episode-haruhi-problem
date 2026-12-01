# Highest-score path slices with two low-score short cycles

Within the pinned [two-short-cycle model](two-low-short-tight-2429.md), this excludes raw score 35 for all 37 paths of score 29, and every allowed raw score (34, 35, 36) for the unique path of score 31. The rest of these raw groups are not settled by this check.

For raw score 35, the score identity permits at most one duplicated circular-class incidence. With zero duplicates there may be at most two anchors. With one duplicate there must be just one anchor. The 37 score-29 paths require two score-three circles. Out of 10,256,400 path/donor/relabel trials, only 264 placements meet the individual duplicate budget, and none shares a repeated-letter six-state with its path. Each was rebuilt as a word and checked independently. Only 20 pairs meet the joint duplicate budget, using `|P∩A| + |P∩B| + |(A∩B) outside P|` to count repeated incidences exactly.

With no duplicate, joining the three pieces into at most two anchors requires a repeated-state contact. Since the path has no such contact, the two donors must meet. With one duplicate, a single circular-class contact cannot connect three pieces. Again the required additional repeated-state contact must join the donors. None of the 20 pairs has such a contact, so there is no feasible anchor quotient.

For the unique score-31 path, raw score 34 requires scores 1+2 and no duplicate; raw score 35 requires 1+3 or 2+2 and at most one duplicate; raw score 36 requires 2+3 and at most two duplicates. Every score-one and score-two donor placement hits the path in at least two circular classes; every score-three donor placement hits it in at least three. These thresholds suffice: the score-three donor is mandatory at raw score 36. This follows from testing all 1,632,960 path/donor/relabel trials against their stated thresholds. Raw scores 33 and 37 were already arithmetically excluded.

```sh
node research/dot/verify-two-low-short-high-paths.js
```

The pinned input hashes and exact output counts are checked. This does not change the unrestricted numerical bounds.
