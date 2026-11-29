# Covering certificates strengthened by shared-pair limits

This is a scoped completion test, not a defect-17 exclusion. It asks whether an existing set of fixed pieces, after their rotation classes are contracted, can be completed by ordinary rings with no cycles in the quotient incidence graph. It is a test of a candidate's complement rather than of its standalone sequence length.

## Exact certificate

Contract the fixed pieces and retain each uncovered class as its own vertex. Discard a candidate ring if two of its classes collapse to the same vertex: in the zero-loop case this would already create a cycle. The remaining ring is a six-element set of quotient vertices. A connected completion from \(n>1\) quotient vertices must have exactly \(k=(n-1)/5\) rings. Every vertex must belong to at least one chosen ring. Two chosen rings cannot both contain the same pair of quotient vertices, or they give an incidence cycle of length four.

Take nonnegative integer weights \(y_v\) on vertices and \(z_{uv}\) on unordered pairs, and a positive integer scale \(d\). Check for every eligible ring \(A\) that
\[
\sum_{v\in A} y_v-\sum_{\{u,v\}\subseteq A}z_{uv}\le d .
\]
Summing over a completion would give \(\sum_v y_v-\sum_{\{u,v\}}z_{uv}\le dk\). A strict reverse inequality is thus an exact obstruction. Setting all pair weights to zero recovers the fractional covering-only certificate. The optional numerical linear program only proposes weights: the checker uses integers throughout and needs no numerical solver.

The shared-pair test is one member of a wider family. For any nonempty set \(Q\) of quotient vertices, a forest satisfies \(\sum_{A\text{ chosen}}\max(0,|A\cap Q|-1)\le |Q|-1\). This follows by restricting the incidence graph to \(Q\) and the ring vertices meeting \(Q\), dropping empty intersections. With cycle-rank allowance \(\ell\), the right hand side becomes \(|Q|-1+\ell\). A future extension may price those constraints and account for the costs of exceptional pieces, provided their candidate catalogue is complete and their permissible overlaps and loop budget are proved. This verifier implements only pairs, ordinary rings and zero loops.

## Controls

- 29 distinct real zero-rotor root masks from the fully accounted [deficit-four](u24-marked-d4-low-accounted.md) and [deficit-two](u24-marked-d2-low-accounted.md) replays: all are already known impossible by exact completion. Coverage alone gives 15 certificates; allowing pair weights gives 22, including those 15.
- Three comparatively hard zero-rotor roots saved from the [deficit-23 replay](README.md#deficit-twenty-three-excluded): neither filter certifies any of these.
- Six constructed positive controls, with 1, 2, 8, 24, 48 and 72 pairwise disjoint selected rings. The synthetic root contains one vertex of every selected ring and all other vertices outside those rings. Each selected ring attaches exactly once and covers five new vertices. Neither filter rejects any. These are positive ring-completion controls, not playlist witnesses.

Replay locally with Python, SciPy and Node:
`python3 research/dot/verify-ring-cover.py --write-certificates certs.json`. To check the resulting 37 certificates using only Python's standard library and the ordinary-ring catalogue, run
`python3 -S research/dot/verify-ring-cover.py --check-certificates certs.json`.

The seven additional certificates demonstrate that two pieces competing for the same pair of classes can make a coverage-feasible arithmetic problem impossible. Failure on all three harder roots prevents treating this as a general replacement for exact forest search. In particular, neither Halfar's defect-17 candidates with exceptional pieces nor the 5,902 bound have been decided.
