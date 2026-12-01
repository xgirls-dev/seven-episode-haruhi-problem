# Ordinary-kernel row caps through shortfall five

This extends the [budget-four census](defect17-shortfall-budget34.md) to total shortfall five, across all ordinary nonborrowed kernels of weight at most 102. It does not fix the number of joins, parity profile, or other components.

For a constituent chain, put (d=5+2h-r). If (dle5), then (rge2h), so its distinct ownership count (6r-hle720) implies (hle65). The pinned (D_0) bound rules out (43le hle65) at this shortfall. It also implies nonnegative shortfall for smaller (h); the class-count inequality implies it for larger (h). Thus a kernel of total shortfall at most five uses only the 2,307 normalized input templates, generated in two ways from the pinned tables.

The verifier enumerates every normalized prefix at permitted weight and shortfall, pruning only arithmetic and disjoint class ownership. Its bit mode caches compatible relative placements and composes labels; the literal mode tries the allowed absolute entries and tests their individual classes. Both give 258,336,122 visits including the empty root, with 1,380 occupied bins. Every one of the 1,001 old bins agrees byte for byte, and 379 exact-five bins are new. Absent bins tighten 287 row-cap cells, compared with 267 through budget four; none changes the cells at three joins or fewer.

At the scalar relaxation layer alone, these tightened caps remove 1,442 profiles compared with the budget-four overlay (524, 697, 221 and 0 across the four excess counts). Keeping the prior mixed-packing filters as well, the count drops from 996,429 to 994,987, including 1,237 profiles at retained weight 91 or greater. These are arithmetic profiles, not complete playlists, and the scalar and mixed reductions are alternative counts, not additive. The unrestricted length range is unchanged. In particular, the budget-five result alone is weaker at (s=11,h=36) than the [separate complete eleven-link proof](residual17-w102-eleven-link-closed.md).

```sh
p=research/dot
c++ -O3 -std=c++20 "$p/verify-defect17-shortfall-budget5.cpp" -o check-five
node "$p/verify-defect17-shortfall-budget5.js" capD.txt capD_r.txt ./check-five grid.txt mixed
```

Omit `mixed` to check the scalar reduction alone. With `geometry-only`, the wrapper omits both profile censuses.
