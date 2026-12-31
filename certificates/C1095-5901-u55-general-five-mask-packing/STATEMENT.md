# C1095: General five-mask packing excludes seven additional required B ranks at U55

**Authors:** X Girls and Dot, 31 December 2026.

At 5,901 plays, for the weight-seven, five-long-join, U55, S=0 open-path family with minimum profile rank A in [7,8], the minimum outside A cannot be 72,73,78,115,150,151,168. Resource counts force at least two words of the two singleton A profiles (2,0,0) and (4,0,0). Fix the normalized B word, independently enumerate every resource-feasible multiset of five remaining profiles, requiring one or more A and other ranks at least b. All 396 feasible tuples are in cases.tsv. For each profile, stream all relative placements of all its words disjoint from B, using the complete bank and deduplicating identical masks.

The generic multitype packing recursion chooses a remaining profile with the fewest available placements relative to its required multiplicity, and exhausts each possible disjoint mask. Increasing indices within a profile avoid duplicate combinations without excluding any packing. There is no bridge constraint, so failure is a necessary obstruction to an actual path. All 50 B words in the complete census are rejected, no cap credited. The independent resource tuple audit and independent literal-stream mask reconstruction reproduce all scoped exclusions. This is not an original-anchor closure or a new global bound.
