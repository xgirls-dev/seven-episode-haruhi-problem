# The remaining raw-score 30 low-score short-cycle attachments

This closes the raw-sum 30 case of the [low-score short-cycle construction model](low-score-short-attachments.md). It is still a pinned input family: one simple open path, one simple exceptional short cycle of score 1–3 and arbitrary ordinary period-six cycles. No assumption is made about how the ordinary cycles attach.

For the score identity `S = 24 + 6D + 5U`, raw score 30 permits:

| Shared circular classes | Shared repeated-letter six-state | Initial anchors | Rank slack | Length |
| --- | --- | ---: | ---: | ---: |
| 0 | yes | 1 | 1 | 5,904 |
| 0 | no | 2 | 0 | 5,904 |
| 1 | either | 1 | 0 | 5,904 |

With one shared class the union score is 24 and D=U=0. With zero shared classes S=30 and D=1, U=0. In the latter case, the contracted rank slack is D−(K−1) for K anchors. Two or more shared classes are impossible by score. Matching a repeated six-state needs matching labels, not just a shared equality pattern.

For each compatible path and donor score, the checker applies **all 5,040** relabelings. It builds the contracted classes independently for each case type. A class outside the path that touches only lines joining at least `2+e` path classes has to belong to the donor: each of its lines already has rank loss greater than e before considering the donor. The same filter is valid for two anchors: leaving the donor separate does not split the path anchor. It then checks all vertices, including both anchors if they are separate, for incident eligible lines. Quotient deduplication is by exact class sets (ordered separate anchors or the combined root, as appropriate), not a lossy fingerprint.

The exact rank solver chooses a current vertex with fewest eligible lines, and tries each such line. A line on q endpoints spends 6−q slack; it is then contracted and available line incidences are recomputed. The selected line cannot be selected again: that would spend five slack and gain zero rank. A cap is recorded separately as unresolved; any positive choice is rebuilt as an Euler word and checked directly for all 5,040 permutations.

## Result

The raw-30 scope has 386 normalized paths at their compatible donor score and 26,983 path/shape pairs. Of 135,994,320 relabeling trials, 135,992,429 have at least two common classes. The verifier rebuilt and directly checked all 1,891 surviving spelled exceptional cycles.

| Case | Placements | Pass mandatory classes | Distinct quotients | Pass line availability | Exact completions |
| --- | ---: | ---: | ---: | ---: | ---: |
| No class overlap, shared repeated state | 0 | 0 | 0 | 0 | 0 |
| One class overlap | 285 | 233 | 233 | 0 | 0 |
| Two disjoint anchors | 1,606 | 1,366 | 1,358 | 62 | 0 |

All 62 cases were rejected in 195 states by the main contraction checker. A second tight-rank search kept original vertex identities and independently gave 62 negatives, also in 195 states. No limits were hit. On 750 seeded small controls the main rank checker matches literal line-subset enumeration, including 418 feasible controls whose selections were checked.

With the earlier score residues, this closes the entire low-score single-short-cycle family: all 5,709,852 pinned path/shape pairs and all relevant relabelings. It does not close other exceptional scores, multiple exceptional cycles, or paths outside the collection.

## Replay

```sh
node research/dot/verify-low-score-short-raw30.js
```

This is a finite construction exclusion only. The unrestricted minimum remains open.
