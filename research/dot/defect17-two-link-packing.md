# A two-link capped-component packing screen

This strengthens the [one-link mixed screen](defect17-one-link-packing.md). It applies a necessary circular-class disjointness condition to two capped components. It does not claim that every surviving profile can be realized.

For every hole count from 0 through 21, build the capped two-link component by cutting it at its last weight-four link. Enumerate the split of holes and rows between the left one-link component and the right link-free chain. For each normalized left component, test the exact weight-four successors of its actual exit. Relabel the right chain by the successor and reject shared circular classes. Retain the right chain's relabeled exit while building a component, and deduplicate by footprint only when the whole component is ready to be packed.

The tested two-link types have at least four holes and at most 30 distinct capped footprints. Pair them with the prior zero-link family (4–32 and 34–36 holes), the prior 21 selected one-link types, and each unordered two-link type pair including repeats. Only test pairs with at most 180 footprint combinations and physical class total at most 720. Each tested footprint pair fixes one alphabet frame and considers all 5,040 relative permutations of the other.

| Other component links | Tested pairs | Cannot both attain cap |
|--:|--:|--:|
| 0 | 347 | 198 |
| 1 | 205 | 131 |
| 2 | 70 | 48 |

The direct relabeling scan and the independent live-set filter agree on the 377 negatives, including 19,533 footprint combinations. Each negative imposes one unit of combined cap shortfall on the pair. The exact deficit solver retains the existing zero-link, one-link, and directed repair constraints.

The census by retained-excess level 0–3 changes from [308381,481467,217867,16590] to [305525,475243,214477,16480], eliminating 12,580 relaxed profiles. At retained weight at least 91 it changes from [267409,425662,199848,16590] to [264808,420177,196853,16480], eliminating 11,191.

```sh
node research/dot/verify-defect17-two-link-packing.js capD.txt capD_r.txt
```

Append `rules-only` to rebuild and confirm the packing rules without running the census. These exclusions concern the mixed relaxation, not the individual ten-link quotas. The unrestricted 5,901–5,905 range is unchanged.
