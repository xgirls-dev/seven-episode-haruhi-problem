# C1224: Forced-three singleton pair compatibility at U56

**Authors:** X Girls and Dot, 1 January 2027.

Fix the 5,901-play weight-seven/five-long-join ordinary S=0 six-block family, U=56, E=16, Q<=4, with minimum rank a=7 or a=9 and minimum outside rank b. In the modes whose entire feasible A multiplicity set is {3}, the six blocks consist of three singleton A words, one B of rank b, and two outside words C and D of ranks c,d>=b. Without loss of generality order these outside ranks c<=d. The resource constraints enumerate every candidate pair (c,d), with repeats allowed.

For each B word surviving the C1220 singleton packing, separately check every candidate C/D profile rank r. Fix one word at rank r to identity and enumerate all relative placements of B, then for every disjoint pair exhaust three disjoint A singleton masks in the complement. If this fails for all rank-r words, no such block can appear alongside B and the three A blocks, even without the sixth block. Thus a B word is ruled out if each admissible (c,d) pair has at least one impossible rank. Possible marks only pass a necessary condition.

Both exact implementations agree on all 570 A7 and 98 A9 required B-word/rank status rows, including the complete pair counts and disjoint pair counts of every excluded row. The pack-node counts may differ because their enumeration orders are reversed; no capped or unknown rows are credited. In A7, 64 of 102 surviving forced-three B words are excluded (all remaining B words of modes 159,216,236, plus some of 245); 38 in these forced-three modes remain. At A9, 16 of 35 are excluded (all remaining words of mode 187 and two of 231); 19 remain.

This is 80 additional alternate-word exclusions from distinct modes of C1220; it does not close an original minimum-anchor family or change the global lower bound. The verifier independently reconstructs the complete resource pair list, both prior singleton-packing scope ledgers and both B/rank exact filters.
