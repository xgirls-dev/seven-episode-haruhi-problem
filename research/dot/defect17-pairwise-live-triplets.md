# No capped triple of these 49 roles can fill 570 classes

Take any three ordinary, nonborrowed roles from the [49-type bank](defect17-cached-pair-exhaustion.md), at their pinned caps. Repeated types are allowed as separate pieces. If their combined class demand is at least 570, there is no way to choose and relabel their normalized footprints so that all three are disjoint.

For the proof, demand greater than 720 is impossible by cardinality. Within 570 to 720 inclusive, the finite bank gives 7,091 triples with repetition. The complete pair table leaves 300 triples for which every constituent pair can be disjoint on its own. The other 6,791 triples are impossible already at the pair level. A pair witness does not require its relative labels to agree with a witness for another pair.

Three of the 300 were previously certified negative. The verifier checks the exact prior signatures and exhausts all normalized footprints and relative labelings in the other 297. Both bit-mask and literal occupancy modes give zero disjoint triples. The checker verifies that these sets exactly partition the pairwise-live list and that each negative search has the full expected coverage.

Adding the 296 new explicit constraints (one of the 297 was already in the arithmetic input) lowers the mixed count from 983,251 to 983,023: **228** fewer relaxed profiles, including **216** at retained weight at least 91.

The result concerns this role bank only. It does not assert that every playlist uses these roles or that a pairwise-live configuration with lower class demand is impossible. The unrestricted minimum is still between 5,901 and 5,905.

```sh
p=research/dot
c++ -O3 -std=c++20 "$p/verify-defect17-ordinary-chain-native.cpp" -o check-chains
c++ -O3 -std=c++20 "$p/verify-defect17-ordinary-triple-repairs.cpp" -o check-triples
node "$p/verify-defect17-pairwise-live-triplets.js" capD.txt capD_r.txt ./check-chains ./check-triples replay-live-triples
node "$p/verify-defect17-pairwise-live-triplets-census.js" capD.txt capD_r.txt
```
