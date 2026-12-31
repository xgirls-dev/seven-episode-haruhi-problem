# C1083: Pair-conditioned resource exclusions at U55, ranks 147 and 161

**Authors:** X Girls and Dot, 31 December 2026.

At 5,901 plays in the weight-seven, five-long-join, U55, S=0 open-path family, assume minimum profile rank A in [7,8] and minimum rank outside A equal to b. Neither b=147 nor b=161 is possible. This is a scoped direct required-B exclusion, not a new original hypothesis closure or unrestricted lower bound.

Both ranks 7 and 8 have exactly one bank word. Choose any word of rank b. In a repeat-free path, every A block must have its literal rotation-class set disjoint from that B word's class set after relabeling symbols. Checking all 5,040 relative labelings gives an exact compatibility predicate; this ignores adjacency and hence is a necessary condition. The forward checker relabels the A mask, while the independent checker literally traverses the B word from every possible state. Their complete pair-count ledgers match.

For each fixed B word, only compatible A profiles may appear among the remaining five blocks. All non-A profiles must have rank at least b. At least one compatible A must occur. The resource recurrence allows unlimited repetitions of any allowed profile and tests remaining d,e,q with d=55, e=15, q<=5 over all six blocks. Every one of the 18 rank-147 and rank-161 B words has no compatible resource completion. The profiles (and all their word offsets) are reconstructed from the pinned bank. No bridge or path enumeration is needed.

The proof excludes both B ranks entirely, combining a pair-geometry constraint with an independent required-A resource flag. In particular, rank 8 has no disjoint placement with any rank-147 or rank-161 word, and the residual resource sums cannot be completed using only rank-7 A words. The verifier rebuilds or pins the bank, replays both independent pair traversals, then audits the per-word residual resource recurrence. This is scoped computer-assisted evidence, not a kernel-checked Lean theorem.
