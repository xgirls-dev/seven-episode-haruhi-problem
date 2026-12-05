# C052: Complete first-interior (2,36) exclusion

In the cost-137 W102/V35, H48/R128 slice with one open nonborrowed chain, nine links and marked shortfalls 3+15, no completion exists with the heavy chain at zero-based position 1 and light/heavy hole counts (2,36). Reversal excludes the corresponding mirror case.

The uncapped literal and bitset traversals agree on 4,488 arithmetic profiles, 26,504 right exteriors and 142,450,560 relative joins. There are 1,180,592 disjoint normalized placements, 153,435 raw signatures and 70,276 symmetry orbits. Two-sided reachability excludes 746,312 placements in 49,607 orbits. The remaining cases are covered by 1,940 same-mask proofs for 197,552 placements, 2,921 block-envelope proofs for 157,248 placements and 4,540 individual proofs for 79,480 placements.

Each block envelope combines two full mask groups (a group can be a singleton). It allows the union of their allowed classes and first suffixes, and requires only the intersection of their required classes. Every completion of either original group satisfies the relaxation. The verifier reconstructs the partition, rejects repeated assignments, and checks the integer inequalities against the 62-row budget. Archived weights are rescaled with integer rounding and verified as archived.

Run `sha256sum -c SHA256SUMS && python3 verify.py` with Node.js and Python 3. The replay does not use an optimizer. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This does not improve the unrestricted lower bound.
