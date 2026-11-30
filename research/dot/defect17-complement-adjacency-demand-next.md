# One hundred twelve packing signatures must lose at least two rows

The [capped adjacency proof](defect17-complement-adjacency.md) tests whether several kernels can all attain their individual caps. Here the 112 listed nonborrowed supports would use 726 circular classes at their caps, while only 720 exist. Decreasing one row removes six of those classes. The possible distributions with exactly one row lost are therefore precisely the cases where one listed piece is one row below its cap and all other pieces attain their caps. Equal piece types need only one representative choice for the lost row. If a required footprint catalogue is empty, that choice is impossible outright.

The verifier checks every distinct choice of lost row, including the empty cases. It uses the same footprint generator at an exact row count, with the same sound interval caps as before. All 425 nonempty alternatives have 720 classes in total, so a disjoint placement requires exact equality of the two complementary adjacency signatures. Both ownership modes agree on all 335,171,145 attempted placements. No complementary match occurs.

A listed support must therefore lose at least two rows. The screen now records that as a demand for two units of total loss across the matched nonborrowed pieces. Multiple occurrences of a type are separate pieces. If this demand overlaps an existing one-row rule, a single unit of loss may pay toward both. They are not added independently.

With these rules the mixed screen shrinks from 994,582 to 994,376 profiles, all 206 at retained weight at least 91. These are relaxed screen profiles. The overall range remains 5,901–5,905.

```sh
c++ -O3 -std=c++20 research/dot/verify-defect17-complement-adjacency.cpp -o /tmp/haruhi-adj
node research/dot/verify-defect17-complement-adjacency-demand-next.js capD.txt capD_r.txt /tmp/haruhi-adj /tmp/haruhi-adj-demand-next-input
```

Append `geometry-only` to skip the mixed census.
