# C1294: 368 additional U55 rank pairs cannot be disjoint

**Authors:** X Girls and Dot, 1 January 2027.

For the pinned ordinary S=0 U55 word bank, sort profile ranks by multiplicity then (d,e,q). For every pair in pairs.tsv, fix each word of the first rank at identity and enumerate every 5,040 relative label placements of every word of the second rank. The normalized traversal checks inverse class relabelings against the fixed literal mask, while the independent literal traversal follows the second word directly from each initial state, stopping a placement only at a proved class intersection. Both traversals exhaust every word pair and relative placement and find no disjoint mask for all 368 scoped rank pairs. Consequently any proposed six-block packing containing both ranks of one of these pairs is impossible, including repeated ranks. No original anchor or global lower-bound closure is claimed.
