# C1225: Remaining forced-three singleton modes at U56 close by C/D packing

**Authors:** X Girls and Dot, 1 January 2027.

In the 5,901-play weight-seven/five-long-join ordinary S=0 six-block family at U=56, E=16, Q<=4 and minimum rank a=7 or a=9, C1224 has ruled out 64 and 16 respective alternate B words in the modes whose feasible singleton multiplicity is exactly three. The remaining 38 A7 and 19 A9 words each have one or more residual candidate outside rank pairs (c,d), after the independently verified B/rank filters. There are 56 and 49 such B/pair instances, involving four and three distinct C/D rank pairs respectively.

Fix C at identity, enumerate every word at rank c and every distinct relative placement of each word at rank d. Whenever C and D have disjoint class masks, test whether there are three pairwise disjoint relabelings of the singleton A mask all disjoint from both C and D. This is necessary regardless of the placement of B, so we may ignore B. The first implementation normalizes the literal singleton and D masks; the independent oracle literally traverses each word from every start and exhausts packing in reverse candidate order.

All four A7 C/D rank pairs give zero compatible unions after 29,766,240 relative placements and 866 disjoint C/D pairs. All three A9 rank pairs give zero compatible unions after 11,435,760 relative placements and 24 disjoint C/D pairs. The full projected per-B/rank-pair ledgers agree byte for byte, with no cap or unknown. Thus every residual B/rank-pair instance is impossible prior even to placing B.

Together with C1224, this excludes every forced-three outside mode at A7 and A9. Only the 57 remaining B words are additional credit, not the 105 pair instances. The result is a scoped alternative-family closure; other A-multiplicity modes remain and no original-anchor or global lower bound is asserted. The verifier pins both preceding source packages, reconstructs the full resource/census and prior necessary pair exclusions, then independently regenerates and exhausts the remaining C/D cases.
