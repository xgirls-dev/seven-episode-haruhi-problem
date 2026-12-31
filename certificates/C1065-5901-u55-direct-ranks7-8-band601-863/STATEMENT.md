# C1065: Direct special anchor excludes B=[601,863] for minimum ranks 7–8 at U55

**Authors:** X Girls and Dot, 31 December 2026.

**Claim.** In the 5,901-play, weight-seven, five-long-join, S=0, U=55 open-path family, neither P0 nor P1 has minimum block-profile rank in A=[7,8] and minimum block-profile rank outside A in B=[601,863]. This excludes only one B band, not the complete original A family or an unrestricted lower bound.

A consists of the singleton profiles (2,0,0) and (4,0,0). Six A blocks alone have total d≤24, not 55, hence every candidate has a minimum rank outside A. If this minimum belongs to B, each block is in A, in B, or of rank >863, and at least one B block must occur. Choose an A block as the anchor, relabel it to the standard state and reverse the path if needed so no more than two blocks precede it. The resource predicate admits both special intervals, requires B (A is already supplied by the anchor), and uses threshold 864 for all other blocks. The case where every block is in A or B is included, not assumed impossible.

The independently audited direct A census contains 2 eligible words and 12 pattern-position hypotheses. All vectors have zero terminal visits; an independent uncapped replay matches every vector. Resource-infeasible A anchors are excluded by the independent census. This scoped interval is one of the 16 disjoint B bands spanning ranks 9–863. Only after every B interval is excluded can all original minimum-rank-7/8 hypotheses be credited. No original-count or global-bound change is claimed.

The verifier pins or rebuilds the bank, reproduces the census, audits exact vectors and replays them uncapped. `--smoke` audits without path replay; `--oracle` additionally replays the independent top-down resource predicate. This is a computer-assisted result, not kernel-checked Lean.
