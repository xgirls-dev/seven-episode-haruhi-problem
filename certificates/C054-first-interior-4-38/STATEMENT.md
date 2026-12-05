# C054: Complete first-interior (4,38) exclusion

In the cost-137 W102/V35, H48/R128 slice with one open nonborrowed chain, nine links and marked shortfalls 3+15, no completion exists with the heavy chain at zero-based position 1 and light/heavy hole counts (4,38). Reversal excludes the corresponding mirror case.

The uncapped literal and bitset traversals agree on 914 arithmetic profiles, 20,192 right exteriors and 146,926,080 relative joins. There are 2,176,384 disjoint normalized placements, 159,036 raw signatures and 57,738 symmetry orbits. Two-sided reachability excludes 1,778,560 placements in 47,275 orbits. The remaining cases are covered by 1,652 same-mask proofs for 266,336 placements, 683 block-envelope proofs for 65,856 placements and 1,768 individual proofs for 65,632 placements.

Each block envelope combines two full mask groups (a group can be a singleton). It allows the union of their allowed classes and first suffixes, and requires only the intersection of their required classes. Every completion of either original group satisfies the relaxation. The verifier reconstructs the partition, rejects repeated assignments, and checks the integer inequalities against the 66-row budget. Archived weights are rescaled with integer rounding and verified as archived.

Run `sha256sum -c SHA256SUMS && python3 verify.py` with Node.js and Python 3. The replay does not use an optimizer. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This does not improve the unrestricted lower bound.
