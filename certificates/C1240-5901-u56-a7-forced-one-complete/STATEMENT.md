# C1240: All forced-one A7 outside modes excluded at U56

**Authors:** X Girls and Dot, 1 January 2027.

In the ordinary S=0 six-block family at U=56 and 5,901 plays, fix minimum singleton A7 and minimum outside rank B8, B17, B22, B25, B26, B57, B58, B67, B68, B74 or B124. Exact resource recurrences force one A block. The eleven B ranks contain 34 words, and ascending and descending resource enumeration yields 95 admissible tuples of four further outside profiles.

The complete B/rank necessary packing screen has 257 rows and leaves 245 B/tuple rows. For each, test B against every pair of the other outside profiles, with the A mask required in the complement. Independent exact replay agrees byte-for-byte on 543 checks; 61 are excluded, leaving 164 tuple rows and 30 B words.

For each surviving tuple, choose three outside ranks with largest total mask size (specified tie-break), and exhaust their disjoint unions that admit an A mask, then test B's relative placement with A still required. Both implementations agree on all 164 checks: 160 are excluded. Only four B67 words with outside tuple (103,103,103,301) remain. Exhaust the compatible unions of three of these outside profiles, ordered (103,103,301), then add the final rank-103 profile. All 32 three-profile compatible unions fail to admit any disjoint placement of the final rank-103 block, across 806,400 comparisons. Both exact implementations agree.

Thus all 34 B words are excluded, completing every forced-one A7 outside mode. This is an alternate-word exclusion, not an original-anchor closure or unrestricted lower bound.
