# Two low-score short cycles at raw score 24 or 29

This is a finite construction exclusion: one simple open path from the same 17,623 normalized paths as the [single-short-cycle analysis](low-score-short-attachments.md), two simple exceptional short cycles of scores 1–3 from its 324 shapes, and ordinary period-six cycles for the rest. The two shapes may coincide before relabeling. Raw score is the sum of the three isolated scores.

## Arithmetic

The score identity is `S = 24 + 6D + 5U`, with D at least the number of extra anchors and U the unused length at cap 5,904. If T is the raw score and r is the number of repeated circular-class incidences, then `S=T−6r`. As the input path score is at most 31 and the two cycle scores sum to at most six, T≤37. The only raw scores allowed by this arithmetic are 24, 29, 30, 34, 35 and 36. The unordered pair census (allowing repetition) has 927,850,950 path/shape choices; 734,742,220 are eliminated by the score arithmetic alone.

At T=24 or 29 one must have r=D=0, with U=0 or 1 respectively. Thus all three pieces have pairwise disjoint circular classes and must belong to one anchor. The only way to connect the pieces is through exactly matching repeated-letter six-states.

## Exact attachment scan

In a connected graph on the path and two circles, some circle is a direct neighbor of the path. Choose it first. Index all repeated donor states by letter equality pattern and score. For a matching path state, enumerate all full relabelings extending the match, then require class disjointness. The second circle must touch either the path or first circle through a repeated state and must avoid every class in their union. Accordingly the checker tests the union of the two pieces' hubs when placing the second circle. Only when both circles touch the path does it skip a symmetric duplicate ordering. Exact typed-array class actions are used for overlap screening; every surviving first circle is also rebuilt as an actual word and checked directly.

| Raw score | Normalized path/two-shape choices | First circle disjoint and attached | Second placements tested after the first circle | Second placements disjoint |
| ---: | ---: | ---: | ---: | ---: |
| 24 | 1,382,714 | 0 | 0 | 0 |
| 29 | 49,347,578 | 12 | 482,580 | 0 |

There were 1,020,988,297 distinct first-circle placement tests across these cases, counted per path and eligible donor score. No ordinary quotient remained. No search cap was hit. All twelve first circles used a score-24 path and score-3 donor; every possible score-2 second donor with the required hub contact then collided with one of the first two pieces. Raw scores 30, 34, 35 and 36 are outside this replay. The unrestricted minimum does not change.

```sh
node research/dot/verify-two-low-short-tight-2429.js
```

The verifier checks the pinned input Git and SHA-256 digests and compares its full result to the certificate. This scan is deliberately separate from the already closed one-cycle scope.
