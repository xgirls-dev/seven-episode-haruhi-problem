# C1104: Hole-aware exact cover excludes three additional required U55 ranks

**Authors:** X Girls and Dot, 31 December 2026.

For the 5,901-play, weight-seven, five-long-join, U55, S=0 open-path family with A=[7,8], minimum rank outside A cannot be 165, 182 or 183. Apply the C1096 exact-cover reduction with enlarged search caps: for each feasible resource tuple and fixed B word, enumerate every compatible relative placement of the five remaining masks. The required resource totals determine exactly how many classes may be holes. Mark forced holes and branch on a rarest uncovered class, either filling it with a compatible remaining mask or spending a hole. These cases exhaust all disjoint packings without requiring bridge conditions.

All 272 resource tuples and 40 B words are independently audited; a separately constructed literal relabeling and alternate pivot checker reproduces every exclusion and relative placement count. No capped row is credited. Scoped result, not an original-anchor closure or unrestricted bound.
