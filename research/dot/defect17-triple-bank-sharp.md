# The sharp three-role load in this bank is 558

Take three ordinary, nonborrowed roles at their pinned row caps from the [49-type bank](defect17-cached-pair-exhaustion.md). The largest total number of circular classes that their footprints can occupy disjointly is **558**. This is a statement about the specified bank and footprint relaxation, not the unrestricted playlist length.

The [previous proof](defect17-pairwise-live-triplets.md) excluded every demanded total from 570 through 720; above 720 is impossible by cardinality. The complete pair table leaves 116 triples with demand 559 through 569 that have a disjoint placement for each pair separately. Five were previously excluded. Both occupancy modes exhaust the remaining 111, and all fail simultaneous triple placement.

A witness at 558 uses types 74, 76, and 200, with respectively 164, 186, and 208 classes. The verifier regenerates their normalized footprints and checks the indicated relative labelings. The independent audit checks that the three actual placed class sets are disjoint. Thus 558 is attained, not merely an upper bound.

The 111 additional negative triples lower the mixed arithmetic count from 983,023 to 982,858, **165 fewer** profiles, including 160 at retained weight at least 91. The overall interval remains 5,901–5,905 plays.

```sh
p=research/dot
c++ -O3 -std=c++20 "$p/verify-defect17-ordinary-chain-native.cpp" -o check-chains
c++ -O3 -std=c++20 "$p/verify-defect17-ordinary-triple-repairs.cpp" -o check-triples
node "$p/verify-defect17-triple-bank-sharp.js" capD.txt capD_r.txt ./check-chains ./check-triples replay-sharp-triples
python3 "$p/audit-defect17-ordinary-triple-witnesses.py" replay-sharp-triples/grid.txt replay-sharp-triples/manifest.json
node "$p/verify-defect17-triple-bank-sharp-census.js" capD.txt capD_r.txt
```
