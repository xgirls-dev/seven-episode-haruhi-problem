# C066: Complete first-interior (6,34) exclusion

In the cost-137 W102/V35, H48/R128 slice with one open nonborrowed chain, nine links and marked shortfalls 3+15, no completion exists with the heavy chain at zero-based position 1 and light/heavy hole counts (6,34). Reversal excludes the corresponding mirror case.

The uncapped literal and bitset traversals agree on 2,307 arithmetic profiles, 15,056 right exteriors and 128,298,240 relative joins. There are 571,776 disjoint normalized placements, 49,354 raw signatures and 19,048 symmetry orbits. Two-sided reachability excludes 382,496 placements in 13,912 orbits. The remaining cases are covered by 886 same-mask proofs for 144,464 placements, 211 block-envelope proofs for 19,584 placements, and 901 individual seam-potential proofs for 25,232 placements.

Each block envelope combines two full mask groups (a group can be a singleton). It allows the union of their allowed classes and first suffixes, and requires only the intersection of their required classes. Every completion of either original group satisfies the relaxation. The verifier reconstructs the partition, rejects repeated assignments, and checks the integer inequalities against the 58-row budget. Archived compact weights are rescaled with integer rounding and verified as archived.

Run `sha256sum -c SHA256SUMS && python3 verify.py` with Node.js and Python 3. The replay does not use an optimizer. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This does not improve the unrestricted lower bound.
