# Incompatible capped supports from tight high-weight profiles

This tightens the [mixed profile screen](defect17-mixed-triple-packing.md). It does not close any individual retained-sequence quota or change the unrestricted length interval.

In a surviving profile with retained weight 96–102 and total cap value 35, every piece must attain its cap to reach value 35. Restrict attention here to selected profiles with two to four nonborrowed sequence pieces, each with at most three links. If a piece has raw weight w and cap value v, it contains 6v + 5w circular classes. The nonborrowed costly-seam deductions cancel in that expression, so the whole retained support in this selection would contain 210 + 5W classes. These arithmetic facts helped choose the tests. The actual obstruction is simpler: the capped pieces cannot be assigned disjoint circular classes at all.

The [frozen family](defect17-capped-support-scopes.json) contains 69 such supports with at most 1,000 combinations of normalized capped footprints per support. The search generates all of those footprints and every relative relabeling. It fixes an alphabet frame for the largest piece, prunes circular-class collisions, and stops at a disjoint placement if one exists. None of the 69 supports admits a placement.

To locate the smaller obstructions, also test all 380 distinct proper submultisets of at least two pieces. Both the bit-mask and explicit-mark runs agree on every result. The resulting negative family reduces to **49 pairs and 12 triples** after deleting supersets of already forbidden supports. The 449 searches visit 184,635,005 trial placements in each mode, with no cap hit.

For every occurrence of one of those supports, at least one of its capped pieces must lose a unit of value. The new constraint is used only on nonborrowed pieces at the tested raw caps. The deficit solver adds it to the existing constraints over the same physical piece indices, so multiple rules are not counted as independent losses unless the optimization actually requires them.

The mixed census changes from [304267,472440,212811,16332] to [304267,471969,212049,16119], removing 1,446 profiles. At retained weight at least 91, it changes from [263617,417498,195215,16332] to [263617,417204,194601,16119], removing 1,121.

```sh
c++ -O3 -std=c++20 research/dot/verify-defect17-capped-support-packing.cpp -o /tmp/haruhi-capped-support
node research/dot/verify-defect17-capped-support-packing.js capD.txt capD_r.txt /tmp/haruhi-capped-support /tmp/haruhi-capped-support-input
```

Append `rules-only` to regenerate the two inputs and replay just the geometry. The overall range remains 5,901–5,905.
