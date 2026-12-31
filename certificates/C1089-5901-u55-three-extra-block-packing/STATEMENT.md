# C1089: Three-outside-A full packing excludes five additional required B ranks at U55

**Authors:** X Girls and Dot, 31 December 2026.

For a 5,901-play candidate in the weight-seven, five-long-join, U55, S=0 open-path family with minimum profile rank A in [7,8], the minimum rank b outside A cannot be 135,154,157,162,213.

Rank 7 and rank 8 are singleton words with profiles (2,0,0) and (4,0,0). At least one B word outside A is necessary. Fix a B word of minimum non-A rank b and normalize it. Exact resource accounting proves that the five remaining blocks have either three or four A words. For each feasible count (x,y) of A7 and A8, enumerate the one or two additional non-A profiles (C and D, with C<=D for two). They must have rank at least b, fill the remaining d/e and respect q<=5; repetitions of profile or word type are permitted. A separate resource recurrence verifies that cases.tsv contains every possibility.

Deduplicate the 5,040 relative relabelings of all C/D words of each required profile, retain placements disjoint from B, and enumerate every disjoint C/D pair, or single C when the count is four. In the remaining complement, test exact placement of the required x and y singleton A masks under all relative relabelings. No join constraints are imposed, so infeasibility is a necessary obstruction to a path. With equal C/D ranks, checking unordered distinct masks covers every disjoint pair. The original run fully rejects every one of the 57 B words across 27 resource cases, with no caps or unknowns. The separate independent checker constructs all relabeled masks by literal traversal from every state, and uses an alternative ordered A packing recursion; all complete pair counts and exclusion statuses match.

These five B ranks are additional scoped exclusions beyond C1083, C1084 and C1088. No original-anchor closure or unrestricted lower bound changes. Verify with the pinned or rebuilt bank and both independent enumerations.
