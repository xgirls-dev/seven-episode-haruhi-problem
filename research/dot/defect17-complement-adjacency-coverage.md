# Coverage audit for the cap-tight, nonborrowed slice

The defect-17 mixed screen has a narrower slice where the row caps contribute exactly the required retained value, 35. Every listed piece must attain its cap in this slice. This audit exhausts that slice under all the following restrictions:

- Retained weight 91 through 102.
- Two through four ordinary pieces, with no borrowed rows.
- Each piece has zero through three weight-four joins. Its hole count is at most 36, 28, 21, or 20, respectively.
- The profile survived the earlier mixed pair and triple screen, before the capped-support additions.

The verifier replays the earlier screen, regenerates its exact-cap typed signatures, and preserves each signature's multiplicity and retained weight. Of 950 distinct signatures, 265 contain an already excluded multiset from the [capped-support screen](defect17-capped-support-expanded.md). The remaining 685 occur exactly once as declarations in the [higher-weight adjacency proof](defect17-complement-adjacency.md) or the [lower-weight adjacency proof](defect17-complement-adjacency-lower.md). The audit compares the entire set, not only its size. The counts before merging identical signatures are 506 and 1,792, respectively.

Thus this restricted slice is exhausted. The audit does not assert a closure for profiles with cap headroom, borrowed rows, more or larger pieces, or weights outside the stated range. The overall length range is still 5,901–5,905.

```sh
node research/dot/verify-defect17-complement-adjacency-coverage.js capD.txt capD_r.txt
```

The [frozen table](defect17-complement-adjacency-coverage.json) gives counts by retained weight. The geometry of each excluded signature is checked by the two linked packing replays; this audit checks coverage.
