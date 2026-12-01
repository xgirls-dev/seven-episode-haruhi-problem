# Four capped pair exclusions from full-load trials

The trial selection came from full-load, nonborrowed ordinary triples in the defect-17 relaxation. For each listed trial, the two roles with the largest class footprints never pack disjointly. This proves an obstruction for the **pair**, even when there is no third role.

An ordinary role is fixed by its number of internal weight-four links and holes. Generate every normalized footprint at its pinned cap, using the [native single-chain enumerator](defect17-ordinary-chain-native.md) in both its window and literal modes and joining chains with every allowed weight-four continuation. An overall relabeling normalizes the first footprint. The two packing engines try all 5,040 relative relabelings for every pair of footprints, with no restriction on the eventual relationship of the two pieces.

| First role (links, holes) | Second role (links, holes) | Relative placements per mode |
|---|---|---:|
| (2,22) | (2,17) | 161,280 |
| (2,22) | (3,8) | 1,330,560 |
| (2,22) | (0,20) | 241,920 |
| (2,26) | (2,13) | 120,960 |

All **1,854,720** placements per mode intersect. Since the test ignores connections and any third role, no completion assumption is needed. Each of these nonborrowed cap pairs therefore loses at least one row in any admissible packing.

```sh
p=research/dot
c++ -O3 -std=c++20 "$p/verify-defect17-ordinary-chain-native.cpp" -o check-chains
c++ -O3 -std=c++20 "$p/verify-defect17-ordinary-triple-repairs.cpp" -o check-packing
node "$p/verify-defect17-native-full-load-pairs.js" capD.txt capD_r.txt ./check-chains ./check-packing replay-full-load
```

Adding all four inequalities in one exact mixed census lowers the count from 989,941 to 989,881: 60 fewer relaxed arithmetic profiles, including 44 at retained weight at least 91. These are not counts of actual playlists.

Arithmetic replay: `node research/dot/verify-defect17-native-full-load-census.js capD.txt capD_r.txt`.

The unrestricted interval remains 5,901 to 5,905 plays.
