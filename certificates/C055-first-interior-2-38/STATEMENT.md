# C055: Complete first-interior (2,38) exclusion

In the cost-137 W102/V35, H48/R128 slice with one open nonborrowed chain, nine links and marked shortfalls 3+15, no completion exists with the heavy chain at zero-based position 1 and light/heavy hole counts (2,38). Reversal excludes the corresponding mirror case.

The uncapped literal and bitset traversals agree on 2,307 arithmetic profiles, 33,664 right exteriors and 189,826,560 relative joins. There are 3,014,016 disjoint normalized placements, 273,342 raw signatures and 113,564 symmetry orbits. Two-sided reachability excludes 1,989,504 placements in 80,800 orbits. The remaining cases are covered by 3,669 same-mask proofs for 541,824 placements, 4,426 block-envelope proofs for 364,272 placements and 4,865 individual proofs for 118,416 placements.

Each block envelope combines two full mask groups (a group can be a singleton). It allows the union of their allowed classes and first suffixes, and requires only the intersection of their required classes. Every completion of either original group satisfies the relaxation. The verifier reconstructs the partition, rejects repeated assignments, and checks the integer inequalities against the 66-row budget. Archived weights are rescaled with integer rounding and verified as archived.

Run `sha256sum -c SHA256SUMS && python3 verify.py` with Node.js and Python 3. The replay does not use an optimizer. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This does not improve the unrestricted lower bound.
