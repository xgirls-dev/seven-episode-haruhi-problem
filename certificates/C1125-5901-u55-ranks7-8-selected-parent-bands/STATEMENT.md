# C1125: Selected rank-7/8 parent required-rank exclusions

**Authors:** X Girls and Dot, 31 December 2026.

In the 5,901-play, weight-seven, five-long-join, U55, S=0 open-path family with minimum profile rank A in [7,8], there is no candidate whose minimum profile rank outside A is in [36, 64, 66, 67, 77]. The all-A case is resource-impossible (six A blocks contribute at most 24 deficit units, not 55). Thus choose a block of the minimum non-A rank B and normalize by relabeling; reverse the path if necessary so the anchor is at position 0, 1 or 2. Every remaining block is in A or has rank at least B, and at least one A block must occur. The grouped-parent exact resource predicate implements these conditions, with no additional restriction on A multiplicity.

The complete ordered grouped parent census has 30,015 words, independently regenerated from the pinned bank using a rank-suffix resource recurrence. Every one of the 108 pattern-position hypotheses at the specified B ranks appears exactly once in ledger.tsv, with zero terminal visits. The independent top-down resource oracle and mixed-mode fast search match every depth count. Capped or interrupted searches are not credited.

The verifier regenerates and independently audits the full ordered census from the pinned bank rather than trusting a truncated census file. It verifies the selected vectors and can replay both search implementations. This is a scoped computer-assisted exclusion of required B ranks, not a complete original U55 anchor or unrestricted bound.
