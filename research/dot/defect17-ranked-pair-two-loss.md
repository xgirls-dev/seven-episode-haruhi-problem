# Negative loss allocations retain which role needs the repair

This is a refinement of the [seven previously certified two-loss bounds](defect17-ranked-pair-repairs.md), for ordinary nonborrowed pairs at their pinned caps. Test every allocation of exactly two lost rows: `(2,0)`, `(1,1)`, and `(0,2)`, with the indicated roles in order.

The geometric proof completes all 21 allocation checks in both modes. Fifteen are impossible, and the six positive relative-label witnesses are independently replayed. In three pairs all two-loss allocations fail, so both roles together must lose at least three rows. The other four pairs have six negative allocations between them.

For an impossible allocation `(a,b)` at total loss two, exclude the whole coordinatewise rectangle with first loss at most `a` and second at most `b`. Any smaller point has total loss less than two, which the earlier proof already excludes. In particular, a failed `(1,1)` can force one role to lose at least two even when there is no improvement to the combined two-row lower bound. We do not turn such a failure into an unsupported lower bound on one role alone.

The deficit solver branches on the two changed coordinates when a rectangle is violated. A feasible extension must increase at least one of them; hence this branching cannot miss a feasible allocation. Thresholds are at most two, so clipping an otherwise larger deficit at three preserves these tests. Existing larger linear thresholds keep their previous clipping rule. The rectangle is attached only to the exact pinned role types, at their own caps and with neither role borrowed. It is oriented by the role types, not by enumeration order. Small direct exhaustive controls check asymmetry, nonconvex allocations, repeated roles, and borrowed roles.

The three combined lower bounds remove 147 profiles. Remembering the six ordered rectangles removes two more beyond those aggregate bounds: 988,092 falls to 987,943 in all, 149 fewer relaxed profiles (101 at retained weight at least 91).

## Replay

```sh
p=research/dot
c++ -O3 -std=c++20 "$p/verify-defect17-ordinary-chain-native.cpp" -o check-chains
c++ -O3 -std=c++20 "$p/verify-defect17-native-two-role.cpp" -o check-pairs
node "$p/verify-defect17-ranked-pair-two-loss.js" capD.txt capD_r.txt ./check-chains ./check-pairs replay-two-loss
python3 "$p/audit-defect17-pair-witnesses.py" replay-two-loss/grid.txt "$p/defect17-ranked-pair-two-loss.json"
node "$p/audit-defect17-pair-loss-box-controls.js"
node "$p/verify-defect17-ranked-pair-two-loss-census.js" capD.txt capD_r.txt
```

The census is a count of arithmetic profiles, not of actual playlists. The unrestricted interval remains 5,901 to 5,905 plays.
