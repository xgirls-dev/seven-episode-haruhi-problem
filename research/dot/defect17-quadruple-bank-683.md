# Four capped roles in the 49-type bank occupy at most 683 classes

For the same ordinary nonborrowed role bank, the [692 bound](defect17-quadruple-bank-692.md) disposes of every greater total. The remaining interval from 684 through 692 contains 3,149 quadruple type multisets with repetition. The complete pair table leaves 823, and the sharp triple bound together with earlier exact triple exclusions leaves 423. The reader verifies this coverage before testing any footprint.

The [directed-count projection](defect17-four-role-projection.md) checks that an actual label bijection would preserve all adjacency capacities in the free classes of one half. Accounting for that bijection, not just sorted counts, is essential. There are 14,555 unions that pass the coarse relaxation; both exact modes then visit 30,686 partial maps and reach no full map. Thus all 423 quadruples fail, and the upper bound falls to **683**.

In the joint arithmetic screen the 422 new constraints (one was already present) remove two relaxed profiles, taking 982,858 to 982,856. This count is not a count of actual playlists.

The [600-class witness](defect17-four-role-witness-600.md) sets a lower bound of 600, so the bank-specific maximum lies in **600–683**. This is not a bound on the unrestricted playlist length, whose interval remains 5,901–5,905.

```sh
p=research/dot
c++ -O3 -std=c++20 "$p/verify-defect17-ordinary-chain-native.cpp" -o check-chains
c++ -O3 -std=c++20 "$p/verify-defect17-native-four-role-projected.cpp" -o check-projected
node "$p/verify-defect17-quadruple-bank-683.js" capD.txt capD_r.txt ./check-chains ./check-projected replay-quad-683
node "$p/verify-defect17-quadruple-bank-683-census.js" capD.txt capD_r.txt
```
