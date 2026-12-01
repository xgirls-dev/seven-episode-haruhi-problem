# Four copies of type 12 attain 600 disjoint classes

Keeping two footprints fixed while replacing the other two improves the previous 599-class placement. Four separate ordinary capped pieces of type 12 now cover 150 classes each. The verifier regenerates the normalized footprint catalogue in both modes and checks all four explicit label maps and the complete 600-class union.

This is a lower witness for the 49-type footprint bank, not a playlist. The unrestricted playlist interval remains 5,901–5,905.

```sh
p=research/dot
c++ -O3 -std=c++20 "$p/verify-defect17-ordinary-chain-native.cpp" -o check-chains
node "$p/verify-defect17-four-role-witness-600.js" capD.txt capD_r.txt ./check-chains replay-witness-600
```
