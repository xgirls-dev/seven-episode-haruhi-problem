# A three-link capped-component packing screen

This strengthens the [two-link mixed screen](defect17-two-link-packing.md) without changing the individual ten-link exclusions.

Use the same recursive last-link composition to generate every capped three-link footprint for hole counts 0 through 20. Keep each left component's real exit until all of its weight-four joins have been made. Generate each split of holes and rows, each exact weight-four successor, and each disjoint right-chain placement. Deduplicate finished footprints only after their remaining boundary is no longer needed.

Select three-link types with at least four holes and at most 30 distinct capped footprints. The selected hole counts are 4, 6, 10, 12, 14, 15, 16, 18, 19 and 20. Pair them with the previous zero-, one- and two-link support and with the unordered pairs of selected three-link types, including repeats. Test only pairs with a footprint-count product at most 180 and combined class count at most 720.

| Other component links | Tested pairs | Cannot both attain cap |
|--:|--:|--:|
| 0 | 257 | 175 |
| 1 | 154 | 108 |
| 2 | 101 | 76 |
| 3 | 40 | 32 |

The two relabeling checks agree on all 391 negatives (17,508 normalized footprint combinations). The resulting pair constraints require at least one unit of combined shortfall, and the census keeps all earlier packing and directed repair constraints.

The resulting profile counts by retained-excess level 0–3 change from [305525,475243,214477,16480] to [304332,472756,213260,16480]. This removes 4,897 relaxed profiles. At retained weight at least 91, the counts become [263682,417814,195664,16480], removing 4,678.

```sh
node research/dot/verify-defect17-three-link-packing.js capD.txt capD_r.txt
```

Append `rules-only` to rebuild just the catalogues and verify the 552 tested pair types. No playlist length is ruled out by this increment alone; the unrestricted range remains 5,901–5,905.
