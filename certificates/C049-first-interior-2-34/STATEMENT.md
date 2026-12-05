# C049: Complete first-interior (2,34) exclusion

In the cost-137 W102/V35, H48/R128 slice with one open nonborrowed chain, nine links and marked shortfalls 3+15, no completion exists with the heavy chain at zero-based position 1 and light/heavy hole counts (2,34). Reversal excludes the corresponding mirror case.

The literal and bitset traversals agree on 7,040 arithmetic profiles, 17,048 right exteriors and 100,537,920 relative joins. The 970,680 disjoint normalized placements give 106,345 raw signatures in 46,216 orbits. Two-sided reachability excludes 391,504 placements in 25,003 orbits. The remainder is covered by 2,608 same-mask proofs for 335,000 placements, 2,329 cross-mask proofs for 197,592 placements and 2,802 single-orbit proofs for 46,584 placements.

Each cross-mask proof covers two to four cases: it allows the union of their allowed classes and left boundary suffixes and requires the intersection of their required classes. Therefore any completion of an original case would satisfy the relaxation. The verifier rebuilds these sets, checks the original assignments do not overlap, and verifies the integer inequalities and the 58-row budget.

Run `sha256sum -c SHA256SUMS && python3 verify.py` with Node.js and Python 3. The checker uses pinned sibling tools from C043, C047 and C048, not an optimizer. The archived weights have been rescaled with integer rounding; the checker verifies the archived values exactly. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This does not improve the unrestricted lower bound.
