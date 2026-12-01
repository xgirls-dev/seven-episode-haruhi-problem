# Long exceptional cycles in a pinned 5,904-play attachment bank

This checks a construction family, not all playlists. The mandatory permutation cycles are supplemented by one open path from seven saved corpora, one or two exceptional cycles from two saved corpora, and only ordinary period-six cycles otherwise. The exceptional selections are one long cycle, one long and one short, or two long cycles. Both long cycles may have the same underlying shape. Long donor shapes have score at least 6 and periods in 125–150; short donor shapes have score at least 4 and periods in 7–109. These floors define the corpus; they are not claimed to be necessary for all shortest words.

The input digests pin the corpus. The scanner accepts open paths with distinct-letter six-symbol endpoints and no repeated six-state, normalizes the first state to `123456`, and deduplicates by length, exact circular-class mask, and exact repeated-letter six-state set. Each simple donor shape is relabeled by all 5,040 alphabet permutations. Its placements are deduplicated on the same exact data. This loses no case for this connectivity test: two with the same data have the same cost and contacts with all other components.

## Necessary conditions and exact replay

The mandatory edges are the 5,040 possible permutation windows. They form 720 directed cycles, one for each circular class. A six-state of distinct letters occupies exactly one such class. Repeated-letter states can instead connect exceptional pieces directly.

Write `A` for the number of distinct circular classes touched by the open path and exceptional circles together, `p` for their total supplementary edges, and `m` for the ordinary cycle count. Ordinary cycles each connect at most five new components. In particular, they must connect the `720-A` untouched classes to at least one anchor. Thus `5m ≥ 720 − A`. The total budget gives `p + 6m ≤ 5904 − 5046 = 858`. Combining these inequalities gives the necessary score:

`6(A − 1) − 5p ≥ 6(720 − 1) − 5 × 858 = 24`.

The scanner uses this before exact contraction. When combining two donors, it subtracts six per repeated class incidence. Summing the path intersections plus the donors' intersection outside the path gives exactly the number of duplicated incidences, including two for any class in all three pieces. Earlier overlap cuts are upper bounds on the achievable combined score.

Next contract all anchors joined by shared classes or shared repeated-letter states, leaving `K` anchor vertices and `720-A` uncovered vertices. An ordinary insertion line connects at most five current components, so the minimum slot count is `ceil((720-A+K-1)/5)`. The scanner separately reports any affordable slot counts above that minimum; those must not be treated as eliminated. At the minimum, slack `e=5m-(720-A+K-1)` is between zero and four. A line projecting onto `b` distinct vertices loses at least `6-b` of that rank budget; no line with `b<6-e` is usable. All required vertices must touch an eligible line. Quotients with the same sorted anchor class masks and slot count are equivalent for this test, since ordinary insertion lines do not visit repeated-letter states.

The independent Python checker reconstructs the quotient from the actual strings and tests the remaining cases using [rank contractions and separator cuts](ordinary-loop-rank-budget.md). Its synthetic controls compare to literal subset enumeration. A node limit is reported separately from a negative; any positive is converted into an Euler word and tested for all 5,040 permutations.

## Result

The full bank contained 17,623 distinct normalized paths and 94 donor shapes. The 89 long shapes supplied 414,120 distinct placements, and the five short shapes supplied 10,584. All retained overlap tests completed within the native cap.

| Exceptional selection | Distinct minimum-slot quotients | Candidates left by line availability | Exact completions |
| --- | ---: | ---: | ---: |
| One long | 7,454 | 6 | 0 |
| Long plus short | 47,874 | 25 | 0 |
| Two long | 8 | 0 | 0 |

There were no affordable extra slots and no truncated or unsupported cases. The independent Python check excluded all 31 candidates in 79 states. With separator cuts disabled, all 31 also fail in 115 states using only degree-one forced lines and the loss of all eligible lines at a required vertex. Thus this pinned family cannot produce a word of at most 5,904 plays. Neither the unrestricted lower bound nor the best known witness changes.

## Reproduction

From a checkout containing the pinned inputs:

```sh
python3 research/dot/replay-long-cycle-joins.py
```

The replay verifies both Git blob and SHA-256 digests, rebuilds the C++20 scan, runs the Python checker, and compares scan counts and the candidate-stream digest against the certificate. It refuses a capped scan, a truncated candidate list, unsupported extra slots, or any nonnegative completion.
