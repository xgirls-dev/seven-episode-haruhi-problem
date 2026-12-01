# Signed adjacency strengthens the nonborrowed complement screen

A seven-symbol circular class has a well-defined parity: cyclic rotation is a seven-cycle, hence even. For distinct symbols (a,b), there are 120 circular classes with (a) immediately followed by (b), by collapsing that directed adjacency into one block. Swapping two symbols outside ({a,b}) pairs the even and odd classes without changing the adjacency. Thus both parity counts are exactly 60.

For a half-packing with disjoint occupied classes, count the ordered pair ((n^+_{ab},n^-_{ab})) in each directed adjacency cell. Disjointness between two half-packings requires the first half to fit coordinatewise within the signed capacities (60-n^+_{ab}) and (60-n^-_{ab}) of the second. Equality is necessary if the two halves together use all 720 classes. Any odd relabeling swaps the two parity channels for *all* cells simultaneously. We therefore keep the two counts paired and identify the two global sign orientations, not a separate sign swap for each cell.

At full load, canonicalize the multiset of rows, with each row itself a multiset of six signed pairs, under that global swap. Away from full load, check a necessary dominance relation. A left row can fit a right capacity row only if its six pairs can be injected into the six capacity pairs with both coordinates no larger. Such a comparison is a six-by-six bipartite matching. The seven rows must then themselves admit a seven-by-seven matching for at least one common choice of global sign orientation. These relaxations forget a common column relabeling, so **a pass is not** a packing. A failure does exclude a packing. Dropping the parity channels gives the preceding ordinary row-dominance condition.

## Regression on actual earlier survivors

The [published unsigned proof](defect17-complement-adjacency.md) had 14 support plans at retained weights 96 and 97 with a nonzero unsigned match count. The old exact relative-frame fallback ruled out all of them. Here the signed screen alone rejects all 14, eliminating all **33** right half-packing hits recorded by the unsigned screen. For each plan both occupancy versions reproduce all nine old unsigned counters and agree on the new signed counters. The replay regenerates the same SHA-pinned footprints. It does not assert any additional profile exclusion, any runtime improvement, or a new global length bound.

Separate synthetic controls passed the ordinary adjacency screen and the global sign-sum bound but failed the signed cell test, at loads 720 and 719. Two positive controls at each load were retained, including an odd relabeling. They check that the signed channels are paired and that the global sign swap is permitted.

## Replay

From the repository root:

```sh
p=research/dot
w=$(mktemp -d)
c++ -O3 -std=c++20 "$p/verify-defect17-complement-signed-adjacency.cpp" -o "$w/check"
node "$p/verify-defect17-complement-signed-adjacency.js" capD.txt capD_r.txt "$w/check" "$w/inputs"
```

The final line reports 14 previously resolved support plans rejected by the signed prefilter and 33 old unsigned hits.
