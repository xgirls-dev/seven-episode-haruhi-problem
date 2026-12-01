# The remaining 369 ranked cached pair trials

This checks the rest of the ranked cached-pair selection after the [first 120 trials](defect17-cached-pair-closure.md). The footprints are normalized ordinary, nonborrowed roles at their pinned row caps. Every relative label permutation is tested, with bit-mask and literal occupancy. Of the remaining 369 pairs, **210** cannot attain both caps at once. The other 159 have independent disjoint witnesses, which do not assert extendability to a playlist.

The 369 tuples are disjoint from the earlier 120. These two passes together cover all 489 pairs of that ranked selection. The selection criterion is not part of the impossibility proof. The portable checker regenerates all normalized role catalogues and checks the concatenated grid digest, the outcome of every search, and exhaustion for each negative row.

Applying only the 210 additional pair constraints changes the mixed count from 985,985 to 983,389: **2,596** fewer relaxed arithmetic profiles, including **1,954** at retained weight at least 91. These are not counts of actual playlists. The unrestricted range remains 5,901–5,905 plays.

```sh
p=research/dot
c++ -O3 -std=c++20 "$p/verify-defect17-ordinary-chain-native.cpp" -o check-chains
c++ -O3 -std=c++20 "$p/verify-defect17-native-two-role.cpp" -o check-pairs
node "$p/verify-defect17-cached-pair-tail.js" capD.txt capD_r.txt ./check-chains ./check-pairs replay-pair-tail
python3 "$p/audit-defect17-pair-witnesses.py" replay-pair-tail/grid.txt replay-pair-tail/manifest.json
node "$p/verify-defect17-cached-pair-tail-census.js" capD.txt capD_r.txt
```
