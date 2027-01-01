# C1221: Complete four-singleton/two-outside packing for selected U56 modes

**Authors:** X Girls and Dot, 1 January 2027.

In the 5,901-play weight-seven/five-long-join ordinary S=0 six-block family with U=56, E=16, Q<=4, fix minimum rank a=7 or a=9. Consider the required outside ranks b where the entire exact A multiplicity set is {4}. At a=7 we consider all 25 such ranks (715 B words). At a=9 we consider b=173,253,254,261,286,326,327,563 (803 B words). C1220's verified singleton packing excludes 252 and 645 of those words respectively. For the surviving 463 and 158 words, fix a B of rank b. The remaining blocks must be four singleton A words and one C word of rank c>=b. Its profile must exactly fill residual d/e and respect residual q. Enumerate the complete C profile and word lists, allowing repeated B and C types.

Fix C at the identity and enumerate all relabelings of B, deduplicating class masks. For every disjoint B/C pair, exhaust four pairwise disjoint singleton A placements in the complement of the combined masks. Both independent traversals return the same complete exclusion ledger. For A7 the search checks 261,762,480 B/C relative placements, with just 18 disjoint pairs, and excludes every one of the 463 B words. For A9 it checks 99,570,240 relative placements, with 11,024 disjoint pairs, and excludes every one of the 158 B words. No capped search or unknown result is credited.

Combined with C1220 this excludes all 25 fixed-multiplicity-four outside ranks at A7 and the eight named ranks at A9. Only 621 new alternate words are counted, as the previous per-word exclusions are already included in C1220. A7 and A9 have 1,207 and 6,834 surviving alternative words respectively after this proof. These are necessary scoped packing obstructions, not original minimum-anchor closures or a global lower bound.

The verifier pins the exact C1220 source package, rebuilds rank and bank census, replays both singleton packing methods within the selected rank scopes to derive surviving B words, independently enumerates all possible C profiles/words, and replays both full packing implementations using literal words.
