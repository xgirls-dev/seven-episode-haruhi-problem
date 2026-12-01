# Four capped roles attain 599 disjoint classes in the 49-type bank

Three separate footprints of type 12 have 150 classes each, and one of type 13 has 149. The manifest specifies one normalized template and one label permutation per role. Regenerating these templates from both native chain modes and applying the four relabelings gives **599 distinct circular classes**. No completion to a playlist is claimed.

Together with the [692-class upper bound](defect17-quadruple-bank-692.md), this gives the interval **599–692** for the maximum capped four-role footprint load in the specified ordinary, nonborrowed bank. The unrestricted playlist interval remains 5,901–5,905.

```sh
p=research/dot
c++ -O3 -std=c++20 "$p/verify-defect17-ordinary-chain-native.cpp" -o check-chains
node "$p/verify-defect17-four-role-witness-599.js" capD.txt capD_r.txt ./check-chains replay-four-witness
```
