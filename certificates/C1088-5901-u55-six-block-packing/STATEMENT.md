# C1088: Full six-block disjoint packing excludes fourteen additional B ranks at U55

**Authors:** X Girls and Dot, 31 December 2026.

In the 5,901-play, weight-seven, five-long-join, U55, S=0 open-path family with minimum profile rank in A=[7,8], no candidate has minimum outside A in the fourteen ranks listed in cases.tsv. The singleton A profiles are (2,0,0) and (4,0,0), and all six A blocks alone cannot reach d=55.

Fix one word B of minimum non-A rank b. The exact resource recurrence proves that for every feasible count (x,y) of the two A profiles, x+y=4. The sixth word C has rank at least b and must exactly fill d/e and respect remaining q<=5. All possible C profiles are listed separately in cases.tsv; all their bank words are included. The resource census is independently regenerated, with no assumption that the B and C words are different types.

Normalize C to a fixed state and enumerate all 5,040 relabelings of B, deduplicating identical rotation-class masks. For each disjoint pair, test exact packing of x rank-7 and y rank-8 masks into the complement of their union, ignoring path join constraints. The two singleton A masks are likewise relabeled over all states. Every one of the 208 B words across the fourteen ranks fails; all 117 resource cases were exhausted, no cap or unknown was credited. A second checker literally traverses B and A words from all states and uses fixed rank-7-first disjoint packing, independently repeating each exact pair count and exclusion.

The fourteen newly excluded ranks are 143,145,146,159,172,174,178,198,199,204,225,238,239,250. This is a necessary geometric packing obstruction before any path search, not a whole original-anchor or global lower bound. The verifier rebuilds or pins the bank, audits the exact cases and complete B census, then reruns both independent enumerations.
