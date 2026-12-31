# C1084: Multi-A disjoint packing excludes fourteen required B ranks at U55

**Authors:** X Girls and Dot, 31 December 2026.

For the 5,901-play, weight-seven, five-long-join, U55, S=0 open-path family with minimum profile rank in A=[7,8], the minimum outside A cannot be any rank in counts.tsv. Both A profiles are singleton words: rank 7 has (d,e,q)=(2,0,0), rank 8 has (4,0,0). Six A blocks cannot reach d=55, so a minimum outside A exists; fix one word of its rank b and normalize it to the identity state.

For each resource-feasible count (x,y) of rank-7 and rank-8 words among the five remaining blocks, the remaining 5-x-y blocks use profiles of rank at least b. The exact resource DP permits repeated profile types as a relaxation, requiring total d=55, e=15, q<=5. The independent count audit reconstructs every feasible count pair for each b. At least one A word is necessary.

Every A block must occupy a relabeling of its literal rotation-class mask, disjoint from the fixed B word and from other A blocks. Enumerate the 5,040 relative relabelings of each singleton A word, deduplicate identical masks and retain placements disjoint from B. The set-packing recursion exhausts the choices of x and y mutually disjoint masks, without imposing path joins. It uses a cap only to mark unknown; no capped search is credited. Across the fourteen ranks, every B word admits no resource-feasible disjoint A packing. The separate literal checker traverses A words from all states and exhausts rank-7 placements before rank-8 (rather than choosing the currently more constrained type), independently reaching the same exclusion for every B word.

Ranks 147 and 161 were already excluded by C1083; twelve additional B ranks are excluded here: 121, 144, 158, 175, 179, 180, 191, 193, 201, 202, 215, 248. This is a scoped packing obstruction before any path search, not a complete A-family or unrestricted lower bound. Verify with the pinned or rebuilt bank using verify.py. No original-anchor count changes.
