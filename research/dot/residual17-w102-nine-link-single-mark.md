# The single-mark case in the fixed W102 nine-link branch is impossible

This covers one family of the fixed, nonborrowed, open ten-chain kernel of retained weight 102, value 35 and nine weight-four links. There are 48 holes and 128 rows, so the required distinct ownership count is (6(128)-48=720) circular classes. A chain's shortfall is (5+2h-r), making total shortfall 18. This certificate assumes all 18 units belong to one chain. The other nine chains are from the three zero-shortfall templates, and have even hole counts. The marked chain therefore also has an even hole count.

## Complete position and relative-label enumeration

Place the marked chain at each of the ten positions. Its left and right runs of zero-shortfall chains are normalized separately, using all 24 allowed labels at every internal weight-four seam. The input generator enumerates the zero runs with both literal marks and bit masks, compares the result with the published saturation histogram, and reproduces the same ten role files byte for byte.

For each pair of exterior runs, the mark must supply exactly the remaining holes and (5+2h-18) rows. The caps for contiguous subruns and the mark's row and hole budget are necessary conditions. Normalize the left exterior run and check all 5,040 relative right alphabet labels when the right run is nonempty. Discard any pair of exterior masks with shared classes. If the left run is empty, normalize the marked entry to 0123456 instead; if the right run is empty, omit its boundary condition.

There is no need to materialize a potentially large catalogue of shortfall-18 chains. Instead, the depth-first scan constructs the mark in the exact remaining class set. A row may use one through six distinct available classes in weight-two order. Between rows it tries every weight-three continuation. At either nonempty exterior seam the fixed three-symbol overlap must agree. All class ownership is checked during the scan, and the exact total row and hole budget forces the whole complement to be covered. Repeated equivalent masks, budgets and entry/exit conditions can share a negative result.

The two ownership modes agree at all ten positions. They checked **618,166** arithmetic-compatible exterior pairs and **3,093,344,728** labels or right-empty tests, leaving **32,053,744** disjoint exterior placements. None admits the marked chain. The recorded logical DFS count includes repeated states served by memoization and is not a count of distinct work.

A nine-link kernel in this scope must have at least two positive-shortfall chains. Other nine-link cases are not covered, and the unrestricted length interval is unchanged.

## Replay

From the repository root, use the pinned D/RX tables described in the [exact-shortfall proof](verify-defect17-exact-shortfall.js):

```sh
p=research/dot
node "$p/verify-residual17-w102-ten-link-two-odd-middle-input.js" capD.txt capD_r.txt grid.txt
node "$p/verify-residual17-w102-nine-link-single-mark-roles.js" grid.txt capD.txt capD_r.txt roles-bits bits
node "$p/verify-residual17-w102-nine-link-single-mark-roles.js" grid.txt capD.txt capD_r.txt roles-literal literal
c++ -O3 -std=c++20 "$p/verify-residual17-w102-nine-link-single-mark.cpp" -o check-nine
node "$p/verify-residual17-w102-nine-link-single-mark.js" roles-bits roles-literal ./check-nine
```

Append a split index from 0 to 9 to replay just that index. The wrapper verifies the complete set of role hashes even for a single split.
