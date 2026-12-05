# C047: Complete first-interior (0,34) exclusion

In the cost-137 W102/V35, H48/R128 slice with one open nonborrowed chain, nine links and marked shortfalls 3+15, no completion exists with the heavy chain at zero-based position 1 and light/heavy hole counts (0,34). Reversal excludes the corresponding mirror case.

The literal and bitset traversals agree on 9,044 arithmetic profiles, 12,796 right exteriors and 64,491,840 relative joins. The 262,528 disjoint normalized placements give 37,424 raw signatures in 21,116 orbits. Two-sided reachability excludes 108,142 placements in 10,177 orbits. The remainder is covered by 1,751 same-mask proofs for 82,384 placements, 1,036 cross-mask proofs for 29,304 placements and 3,193 single-orbit proofs for 42,698 placements.

A cross-mask proof covers two cases: it allows every class allowed by either case, requires only classes required by both, and admits both left boundary suffixes. Consequently any completion in either original must satisfy this relaxation. The verifier derives the relaxed masks and boundary sets and reconstructs the row and boundary potentials before checking exact inequalities and the 58-row budget.

Run `sha256sum -c SHA256SUMS && python3 verify.py` with Node.js and Python 3. The verifier does not need an optimizer. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This does not improve the unrestricted lower bound.
