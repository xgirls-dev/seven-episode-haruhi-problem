# The complete capped pair table for 49 ordinary role types

This closes the pair-feasibility table for the 49 normalized ordinary, nonborrowed role types in the manifest, including two separate pieces of the same type. It does not purport to cover role types outside this bank.

There are 1,225 unordered type pairs with repetition. The checker accounts for 525 prior trials, including the [ranked cached batch](defect17-cached-pair-tail.md), and rejects 33 pairs on class cardinality alone: their capped footprints have more than 720 classes in total. It explicitly rebuilds the roles and replays both occupancy modes on the remaining 667 pairs. Of those, **372** cannot be disjoint at their caps, and 295 have independently auditable disjoint witnesses. The two modes agree on all search counters and decisions.

Of the exact geometric negatives, 26 were already represented in the census. The other 346 and the 33 capacity exclusions together lower the count from 983,389 to 983,251: **138** fewer relaxed profiles, including **103** at retained weight at least 91.

Each negative pair gives a one-row combined lower bound when neither role is borrowed. The mixed count adds only constraints absent from its verified input and does not treat a possible pair as a completed playlist.

```sh
p=research/dot
c++ -O3 -std=c++20 "$p/verify-defect17-ordinary-chain-native.cpp" -o check-chains
c++ -O3 -std=c++20 "$p/verify-defect17-native-two-role.cpp" -o check-pairs
node "$p/verify-defect17-cached-pair-exhaustion.js" capD.txt capD_r.txt ./check-chains ./check-pairs replay-pair-table
python3 "$p/audit-defect17-pair-witnesses.py" replay-pair-table/grid.txt replay-pair-table/manifest.json
node "$p/verify-defect17-cached-pair-exhaustion-census.js" capD.txt capD_r.txt
```

The unrestricted range remains 5,901–5,905 plays.
