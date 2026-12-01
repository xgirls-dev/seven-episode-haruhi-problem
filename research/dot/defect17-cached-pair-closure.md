# Fifty-eight additional capped ordinary pair exclusions

The 120 new trials use normalized class footprints from the established role families. The field `rank` documents how a pair was selected, not how it was excluded. The replay rebuilds each role from the pinned D/RX inputs, checks that its rows are at the prescribed cap, and compares the complete grid digest.

Each trial is an ordinary, nonborrowed pair. Normalize one role's labels and test every relative permutation of the second role. The absolute class list and bit-mask engines agree on all trial outcomes and counters. The 58 negative trials exhaust all pair placements, so each of those pairs must lose at least one combined row before completion is possible. The 62 possible trials retain independently checked disjoint witnesses; they need not be completable as playlists.

The exact joint comparison changes 987,943 to 985,985: **1,958** fewer relaxed arithmetic profiles, including **1,423** at retained weight at least 91.

The census merges these bounds with the [previous signed-off pair constraints](defect17-ranked-pair-two-loss.md). It counts arithmetic profiles in the relaxation, not actual playlists. The unrestricted range remains 5,901–5,905 plays.

```sh
p=research/dot
c++ -O3 -std=c++20 "$p/verify-defect17-ordinary-chain-native.cpp" -o check-chains
c++ -O3 -std=c++20 "$p/verify-defect17-native-two-role.cpp" -o check-pairs
node "$p/verify-defect17-cached-pair-closure.js" capD.txt capD_r.txt ./check-chains ./check-pairs replay-cached-pairs
python3 "$p/audit-defect17-pair-witnesses.py" replay-cached-pairs/grid.txt "$p/defect17-cached-pair-closure.json"
node "$p/verify-defect17-cached-pair-closure-census.js" capD.txt capD_r.txt
```
