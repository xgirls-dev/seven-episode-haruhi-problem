# C053: Complete first-interior (0,38) exclusion

In the cost-137 W102/V35, H48/R128 slice with one open nonborrowed chain, nine links and marked shortfalls 3+15, no completion exists with the heavy chain at zero-based position 1 and light/heavy hole counts (0,38). Reversal excludes the corresponding mirror case.

The uncapped literal and bitset traversals agree on 4,488 arithmetic profiles, 37,344 right exteriors and 188,213,760 relative joins. There are 2,316,016 disjoint normalized placements, 267,390 raw signatures and 119,758 symmetry orbits. Two-sided reachability excludes 1,369,904 placements in 78,421 orbits. The remaining cases are covered by 3,487 same-mask proofs for 374,776 placements, 5,616 block-envelope proofs for 394,912 placements and 7,988 individual proofs for 176,424 placements.

Each block envelope combines two full mask groups (a group can be a singleton). It allows the union of their allowed classes and first suffixes, and requires only the intersection of their required classes. Every completion of either original group satisfies the relaxation. The verifier reconstructs the partition, rejects repeated assignments, and checks the integer inequalities against the 66-row budget. Archived weights are rescaled with integer rounding and verified as archived.

Run `sha256sum -c SHA256SUMS && python3 verify.py` with Node.js and Python 3. The replay does not use an optimizer. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This does not improve the unrestricted lower bound.
