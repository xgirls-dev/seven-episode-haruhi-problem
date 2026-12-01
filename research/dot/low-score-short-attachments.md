# Low-score short-cycle attachments: exact score residues

This checks one simple supplementary path from the [pinned path corpora](long-cycle-join-inputs.json), one exceptional simple cycle of score 1, 2 or 3 from the short-cycle corpus, and only ordinary period-six cycles otherwise. It targets 5,904 plays or fewer. Lower scores are not discarded as approximations.

Put A for the number of distinct circular classes touched by the path and exceptional circle together, p for their total supplementary edge count, and m for the ordinary cycle count. Write D = 5m − (720−A) and U = 858 − (p+6m). Connecting the quotient of classes requires D ≥ K−1 ≥ 0 when the attached pieces give K distinct anchors; budget requires U ≥ 0. For the union score S = 6(A−1) − 5p, direct substitution gives

`S = 24 + 6D + 5U`.

If the isolated path and circle scores sum to T, and their class sets overlap in r classes, then S = T−6r. The actual pinned path scores are at most 31, so here T ≤ 34. The only possible raw sums are 24, 29, 30 and 34. If T is 24, 29 or 34, then r=0, D=0 and U is respectively 0, 1 or 2. These cases must all use a single anchor. Since the two pieces share no circular class, they must visit an identical repeated-letter six-state. At T=30 the arithmetic permits an extra unit of class rank or a one-class overlap; that raw sum is outside this replay's exact target.

## Exact coverage in the tight cases

The checker normalizes every path by its first six symbols and deduplicates its exact length, class set and repeated-letter states. It indexes all repeated donor states by their equality pattern and score. For every path hub with that pattern it enumerates all complete relabelings that send the donor hub to the path hub. The distinct labels in the two hubs fix the corresponding letter map, and the code fills all remaining bijections. Thus this searches every legal actual attachment, not just aligned spellings. Placements with a common circular class are rejected.

In a tight single-anchor quotient, no ordinary line can visit that anchor twice. Before placing the exceptional cycle, a class outside the path whose seven incident ordinary lines all meet the path at least twice is mandatory for the donor: enlarging the anchor cannot make any such line usable. The checker tests that obligation, checks every remaining class and the anchor for an available line, then exactly branches on a required vertex of minimum line degree. A contraction must merge six distinct vertices; a cap raises an error. Quotient deduplication uses the complete union class set, since there is one anchor and a fixed tight slot count.

## Result

There are 17,623 normalized open paths and 324 normalized low-score donor shapes (216 / 53 / 55 at scores 1 / 2 / 3). Of the 5,709,852 path/shape pairs before relabeling, 5,614,672 fail the score arithmetic alone. The tight residue groups add these exact checks:

| Raw sum | Path/shape pairs | Distinct path/shape/relabel trials sharing a hub | Trials passing disjointness and minimum mandatory-class count |
| ---: | ---: | ---: | ---: |
| 24 | 5,739 | 3,763,378 | 0 |
| 29 | 62,403 | 47,062,493 | 0 |
| 34 | 55 | 36,776 | 0 |

No quotient from these three groups remained to search. The 26,983 normalized path/shape pairs at raw sum 30 are not excluded here. This rules out 5,682,869 of the 5,709,852 path/shape pairs, including all their relabelings, under the stated construction model.

## Replay

```sh
node research/dot/verify-low-score-short-attachments.js
```

The replay checks the pinned input digests, then matches the full certificate. T=30 is outside this particular replay and is [excluded in a separate complete check](low-score-short-raw30.md). The unrestricted seven-episode minimum is not resolved.
