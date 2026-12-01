# Twenty-five capped pair exclusions and four stronger row-loss bounds

This proof treats ordinary, nonborrowed pairs in the defect-17 relaxation. It does not assume how either piece connects to the rest of a playlist.

For the first group, take 32 explicitly listed pairs whose roles are at their pinned row caps. In 25 of the 32, no relative labeling yields disjoint class footprints, so at least one row must be lost. The seven positive witnesses are verified separately. The ranking only selects cases to test; it is not used to reject any geometry.

For the second group, the [previous pair proof](defect17-native-full-load-pairs.md) already ruled out simultaneous cap attainment for four pairs. Test both allocations of exactly one total lost row. All **44,231,040** attempted relative placements intersect in both modes. The four pairs now require at least two combined row losses.

Both replays generate the complete normalized roles at the prescribed rows and compare window-pruned and literal chain catalogues. For each pair, an overall relabeling normalizes one role. The other role ranges over all 5,040 label permutations. The bit-mask and literal packing engines agree on all counts and witnesses.

The independent mixed census changes from 989,881 to 988,545: **1,336** fewer relaxed arithmetic profiles, including **949** at retained weight at least 91.

The mixed census applies both groups together, so overlapping arithmetic eliminations are counted once. Its profiles are not actual playlists. The unrestricted range remains 5,901–5,905.

```sh
p=research/dot
c++ -O3 -std=c++20 "$p/verify-defect17-ordinary-chain-native.cpp" -o check-chains
c++ -O3 -std=c++20 "$p/verify-defect17-native-two-role.cpp" -o check-pairs
node "$p/verify-defect17-ranked-new-pairs.js" capD.txt capD_r.txt ./check-chains ./check-pairs replay-ranked
python3 "$p/audit-defect17-pair-witnesses.py" replay-ranked/grid.txt "$p/defect17-ranked-new-pairs.json"
node "$p/verify-defect17-native-pair-repairs.js" capD.txt capD_r.txt ./check-chains ./check-pairs replay-pair-repairs
node "$p/verify-defect17-native-pair-census-joint.js" capD.txt capD_r.txt
```
