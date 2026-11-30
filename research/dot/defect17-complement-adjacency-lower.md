# Adjacency packing exclusions at retained weights 91 through 95

This extends the [circular adjacency test](defect17-complement-adjacency.md) to 215 more nonborrowed three- and four-piece signatures. Their pieces would occupy 665 to 685 circular classes at their row caps. The proof still does not assume anything about how the remaining classes would be covered.

The six outgoing adjacency counts of a row are sorted. Any disjoint union must admit a row matching between the left side and the complemented right side to respect the capacity of 120 for every directed pair of labels. Seventy signatures have no such projected match. For each of the other 145 signatures, try every relative relabeling of any candidate passing the projection, then check class disjointness on the actual footprints. Each exact attempt includes the cross-side class test, not only adjacency counts.

| Retained weight | Signatures ruled out |
|---|---:|
| 95 | 42 |
| 94 | 63 |
| 93 | 36 |
| 92 | 27 |
| 91 | 47 |

The two ownership modes agree on every recorded count, including 281,436,864 primary placement attempts and 55,429,920 exact frame alignments per mode. None gives a full disjoint packing of the listed pieces.

With the [two-row demand rules](defect17-complement-adjacency-demand.md) already in place, the mixed screen falls from 995,102 to 994,582 profiles, removing 520. All are at retained weight at least 91. The global range remains 5,901–5,905.

```sh
c++ -O3 -std=c++20 research/dot/verify-defect17-complement-adjacency-lower.cpp -o /tmp/haruhi-adj-low
node research/dot/verify-defect17-complement-adjacency-lower.js capD.txt capD_r.txt /tmp/haruhi-adj-low /tmp/haruhi-adj-low-input
```

Append `geometry-only` to skip the mixed census.
