# Seven additional ordinary pairs require two lost rows

The roles are ordinary, nonborrowed pieces at pinned caps. Every pair in this batch had a previously certified zero-loss obstruction. Test both allocations of exactly one lost row for 12 ranked pairs. In seven, neither allocation admits disjoint circular-class footprints. Thus those seven require at least two combined losses. The other five retain a possible one-loss allocation in this relaxation.

Both native chain modes reproduce the normalized footprints, and both packing modes agree on all 24 outcomes and counts. A separate audit checks the eight positive relative-label witnesses. Profile ranking chose the trials but proves no geometric exclusion.

Adding the seven constraints to the [previous joint census](defect17-native-pair-repairs.md) lowers the count from 988,545 to 988,092: **453** fewer relaxed arithmetic profiles, including **360** with retained weight at least 91. The unrestricted range remains 5,901–5,905 plays.

```sh
p=research/dot
c++ -O3 -std=c++20 "$p/verify-defect17-ordinary-chain-native.cpp" -o check-chains
c++ -O3 -std=c++20 "$p/verify-defect17-native-two-role.cpp" -o check-pairs
node "$p/verify-defect17-ranked-pair-repairs.js" capD.txt capD_r.txt ./check-chains ./check-pairs replay-ranked-repairs
python3 "$p/audit-defect17-pair-witnesses.py" replay-ranked-repairs/grid.txt "$p/defect17-ranked-pair-repairs.json"
node "$p/verify-defect17-ranked-pair-repair-census.js" capD.txt capD_r.txt
```
