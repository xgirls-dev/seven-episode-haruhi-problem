# Four capped roles in the 49-type bank occupy at most 692 classes

Take four ordinary, nonborrowed roles from the [49-type footprint bank](defect17-cached-pair-exhaustion.md), at their own pinned caps. Repeated types are permitted, but actual placed class sets must be disjoint. Their total class demand can be at most **692**. This is an upper bound in this bank; there is no claim here that 692 is attainable.

Demand above 720 is impossible by cardinality. At 693 through 720 there are 9,712 type multisets. The complete pair table leaves 1,847 with no incompatible pair. The [sharp 558 triple bound](defect17-triple-bank-sharp.md), together with prior exact triple negatives, leaves 440. The reader verifies the complete list before the geometry runs.

Split each quadruple into two pairs. Within each pair, normalize the first footprint and try all 5,040 relative relabelings of the other. Retain only disjoint unions. For the right union to fit the left union's complement, its directed adjacency counts must be dominated after a common relabeling. Sorting within each row and matching all seven rows is a necessary relaxation: a genuine relabeling supplies a valid matching, so a failed match is conclusive. For every passing pair of unions, the checker tries all relative label permutations directly and tests literal class containment or the equivalent bit-mask containment. Neither mode finds a packing for any of the 440.

There are 423 new explicit four-role constraints; 17 were already represented. They do not lower the current mixed arithmetic count or change the unrestricted 5,901–5,905 interval.

```sh
p=research/dot
c++ -O3 -std=c++20 "$p/verify-defect17-ordinary-chain-native.cpp" -o check-chains
c++ -O3 -std=c++20 "$p/verify-defect17-native-four-role.cpp" -o check-four
node "$p/verify-defect17-quadruple-bank-692.js" capD.txt capD_r.txt ./check-chains ./check-four replay-capped-four
node "$p/verify-defect17-quadruple-bank-692-census.js" capD.txt capD_r.txt
```
