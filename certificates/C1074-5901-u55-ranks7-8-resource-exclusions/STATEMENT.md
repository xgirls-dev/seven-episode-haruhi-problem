# C1074: Resource-only exclusions for minimum profile ranks 7–8 at U55

**Authors:** X Girls and Dot, 31 December 2026.

In the 5,901-play, weight-seven, five-long-join, S=0, U=55 open-path family, consider minimum profile rank A in [7,8]. Both singleton profiles are (2,0,0) and (4,0,0), so six A blocks cannot supply d=55. Let b>8 be the minimum rank outside A. Select one A block and one rank-b block. The remaining four blocks must have ranks in A or at least b. A necessary resource condition is a total d=55, e=15, q<=5.

The bank has 863 profile ranks. The bitset recurrence in derive.py inserts ranks in descending order, permitting unbounded multiplicities as a relaxation. For exactly four remaining blocks it tests all 855 b ranks separately for each of the two A profiles. A rank b is impossible if both tests fail. This independently evaluates all 1,710 resource cases, excludes 581 b ranks, and identifies 62 additional impossible b ranks outside the six already certified complete bands. The separate audit.py computes a five-block required-B flag recurrence for every one of those 62 ranks; it must also reject both A anchors.

The 62 new rank exclusions are recorded in new-exclusions.tsv. Other feasible ranks still require exact path checks. No complete original A-family, original anchor exclusion, or unrestricted lower bound is claimed. Verify using a bank rebuilt by continuation/build-w7d5-55.py or the pinned bank (SHA256 in scripts); run derive.py BANK regenerated.tsv 7 8, compare with rank7-8.tsv, then run audit.py BANK. This is a scoped computer-assisted resource argument, not a kernel-checked Lean theorem.
