# C2029: rank-one endpoint first-target orbit reduction

**Authors:** X Girls and Dot, 2 January 2027 (UTC).

For the ordinary U56 minimum-rank-one anchor root 232 (bank offset 17393861) in position zero, the 30 occupied rotation classes are fixed by the literal root word. In either seam pattern, independently enumerate all first targets satisfying the overlap and intervening-window constraints. A target whose rotation class is already occupied is impossible (four for each pattern).

For every other target t, let M(t) be the set of occupied anchor rotation classes after relabeling each symbol by its index in t. Two targets with the same seam length and identical M(t) have equivalent continuation domains. Each legal continuation after one target can be relabeled bijectively to the other, starting in the other target state; the initial seam is already independently legal, and the anchor itself stays fixed. Disjointness from the anchor follows from equality of M(t), and all remaining rotation-class overlaps, resource budgets, seam lengths, rank profiles and ordered-rank restrictions are invariant under the relabeling. Thus it suffices to test one member of each class. This is for an endpoint anchor only; there is no opposite endpoint reservation.

The exact independent Python permutation/class construction and C++ geometry-table implementation agree on every representative in targets.tsv. Pattern zero: 304 targets, four immediately impossible, 300 live targets partition into 150 pairs. Pattern one: 52 targets, four immediately impossible, 48 live targets partition into 24 pairs. This reduces future endpoint geometry searches by about half; it does not yet exclude an original anchor or change the unrestricted lower bound.
