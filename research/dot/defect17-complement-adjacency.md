# Episode adjacency excludes 470 capped packing signatures

This is a meet-in-the-middle test for parts of the defect-17 complement screen. The 470 explicit signatures each have three or four nonborrowed ordinary pieces at their row caps. Their total class counts range from 690 through 720 in steps of five, at retained weights 96 through 102. Their footprints must be disjoint. This proof only excludes the listed cap-attainment signatures and does not assume how any missing classes would be covered.

For a set of circular classes, put the number of occurrences of each directed adjacency a→b in a 7-by-7 matrix. Every ordered pair of distinct labels appears in exactly 120 of all 720 circular classes: glue a immediately before b to get a cyclic order of six objects. This is also checked directly. Each class contributes one outgoing adjacency at every label. Relabeling a footprint permutes the rows and columns together.

Partition a signature into a singleton and a pair, or two pairs. Independently enumerate the normalized capped footprints of each side. In a pair, fix its first piece's entry at 0123456 by relabeling and try every relative relabeling of the second. Drop every overlap within that pair. For each retained left-side matrix, sort the six off-diagonal entries of each row, then sort the seven resulting rows. For the right side, first replace each off-diagonal entry x by 120−x, then perform the same sorts. If the two sides were disjoint, the absolute left matrix would be coordinatewise at most the absolute complemented right matrix. At 720 classes these matrices would have to be equal, so we look for exact equality of their sorted signatures.

For the signatures with fewer than 720 classes, coordinatewise domination implies domination of the corresponding pair of sorted rows. In particular there must be a perfect matching between the seven left rows and seven complemented right rows, allowing a match only when all six sorted left entries are at most the respective right entries. A further cheap filter compares the same order statistic independently across all seven rows. It is necessary because the matching supplies a bijection of rows. Conversely, either test can accept some impossible coincidences because it ignores column consistency. We only use a negative answer.

The projection leaves only 14 signatures with any apparent match, all at weights 96 and 97. For each apparent match the second verifier tries every possible relabeling of one side relative to the other and checks literal class disjointness. It finds no disjoint packing in 166,320 tested alignments per mode. This closes all 470 listed signatures. The bit-mask and literal membership passes agree on every attempted, disjoint, binned, and matching count.

| Retained weight | Occupied classes if packed | Signatures ruled out | Attempted relative placements per mode |
|---|---:|---:|---:|
| 102 | 720 | 96 | 176,186,108 |
| 101 | 715 | 62 | 190,621,061 |
| 100 | 710 | 100 | 198,226,893 |
| 99 | 705 | 51 | 83,782,200 |
| 98 | 700 | 58 | 86,263,563 |
| 97 | 695 | 65 | 130,276,539 |
| 96 | 690 | 38 | 43,400,989 |

The [frozen input manifest](defect17-complement-adjacency.json) groups the two sides, and the verifier regenerates the actual capped footprints, checks their sizes, and replays both passes.

With these certificates added to the existing cap screen, the mixed profile count falls from 996,429 to 995,157, removing 1,272. All removals occur at retained weight at least 91, where the count falls from 884,455 to 883,183. These are counts in a relaxed screen, not complete playlists.

```sh
c++ -O3 -std=c++20 research/dot/verify-defect17-complement-adjacency.cpp -o /tmp/haruhi-adj
c++ -O3 -std=c++20 research/dot/verify-defect17-complement-adjacency-residual.cpp -o /tmp/haruhi-adj-residual
node research/dot/verify-defect17-complement-adjacency.js capD.txt capD_r.txt /tmp/haruhi-adj /tmp/haruhi-adj-residual /tmp/haruhi-adj-input
```

Append `geometry-only` to omit the complement census, or `geometry-96` (through `geometry-102`) to check one weight. The overall range remains 5,901–5,905.
