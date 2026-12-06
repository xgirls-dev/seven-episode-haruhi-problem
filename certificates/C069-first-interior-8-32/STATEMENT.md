# C069: Complete first-interior (8,32) exclusion

In the cost-137 W102/V35, H48/R128 slice with one open nonborrowed chain, nine links and marked shortfalls 3+15, no completion exists with the heavy chain at zero-based position 1 and light/heavy hole counts (8,32). Reversal excludes the corresponding mirror case.

The uncapped literal and bitset traversals agree on 2,307 arithmetic profiles, 4,160 right exteriors and 73,382,400 relative joins. There are 167,328 disjoint normalized placements, 11,119 raw signatures and 3,902 symmetry orbits. Two-sided reachability excludes 97,056 placements in 2,425 orbits. The remaining cases are covered by 291 same-mask proofs for 58,800 placements, 36 block-envelope proofs for 5,520 placements, and 205 individual seam-potential proofs for 5,952 placements.

Each block envelope combines two full mask groups (a group can be a singleton). It allows the union of their allowed classes and first suffixes, and requires only the intersection of their required classes. Every completion of either original group satisfies the relaxation. The verifier reconstructs the partition, rejects repeated assignments, and checks the integer inequalities against the 54-row budget. Archived compact weights are rescaled with integer rounding and verified as archived.

Run `sha256sum -c SHA256SUMS && python3 verify.py` with Node.js and Python 3. The replay does not use an optimizer. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This does not improve the unrestricted lower bound.
