# C048: Complete first-interior (4,34) exclusion

In the cost-137 W102/V35, H48/R128 slice with one open nonborrowed chain, nine links and marked shortfalls 3+15, no completion exists with the heavy chain at zero-based position 1 and light/heavy hole counts (4,34). Reversal excludes the corresponding mirror case.

The literal and bitset traversals agree on 4,488 arithmetic profiles, 13,960 right exteriors and 88,099,200 relative joins. The 284,416 disjoint normalized placements give 36,257 raw signatures in 18,400 orbits. Two-sided reachability excludes 199,936 placements in 13,731 orbits. The remainder is covered by 457 same-mask proofs for 36,800 placements, 479 cross-mask proofs for 20,736 placements and 1,645 single-orbit proofs for 26,944 placements.

Each cross-mask proof covers two to four cases: it allows the union of their allowed classes and left boundary suffixes and requires the intersection of their required classes. Therefore any completion of an original case would satisfy the relaxation. The verifier rebuilds these sets, checks the original assignments do not overlap, and verifies the integer inequalities and the 58-row budget.

Run `sha256sum -c SHA256SUMS && python3 verify.py` with Node.js and Python 3. The checker uses pinned sibling tools from C043 and C047, not an optimizer. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This does not improve the unrestricted lower bound.
