# C1100: Hole-aware exact cover excludes four additional U55 required B ranks

**Authors:** X Girls and Dot, 31 December 2026.

For the 5,901-play, weight-seven, five-long-join, U55, S=0 open-path family with A=[7,8], minimum rank outside A cannot be 120, 128, 152 or 163. Apply C1096's hole-aware exact-cover reduction. Exact resource tuples enumerate all feasible types and multiplicities of six pairwise disjoint ring masks at those ranks. Fix each B word and construct all compatible relative placements for the other five masks. Occupied classes and forced holes are marked, then a rarest uncovered class either belongs to a remaining mask or consumes a hole. Exhausting those two possibilities eliminates all disjoint covers of the prescribed size, without imposing bridge conditions.

The exact independent resource census has 321 resource tuples; all 35 B words are excluded. An independently literal relabeling and alternate pivot checker agrees on every exclusion and compatible-placement count. Budget-capped rows are not excluded; the enlarged finite search cap was sufficient for all rows here. No original-anchor closure or change to the unrestricted interval 5,901–5,905.
