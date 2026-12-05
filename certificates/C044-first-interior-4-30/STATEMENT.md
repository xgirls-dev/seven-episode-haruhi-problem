# C044: Complete first-interior (4,30) exclusion

In the cost-137 W102/V35, H48/R128 slice with one open nonborrowed chain, nine links and marked shortfalls 3+15, no completion exists with the heavy chain at zero-based position 1 and light/heavy hole counts (4,30). Reversal excludes the corresponding mirror case.

The literal and bitset traversals agree on 9,044 arithmetic profiles, 2,092 right exteriors and 13,769,280 relative joins. The 18,812 disjoint normalized placements give 2,637 raw signatures in 1,564 orbits. Two-sided reachability excludes 7,428 placements in 801 orbits. For the remainder, 16 same-mask groups cover 848 placements in 72 orbits, and 691 individual proofs cover the other 10,536 placements. Each compact integer proof establishes that covering 270 required classes takes more than 50 rows.

The verifier caches placements independently in the two exterior traversals, and checks the reconstructed boundary potentials and every required integer inequality. Run `sha256sum -c SHA256SUMS && python3 verify.py` with Node.js and Python 3. No optimizer is required. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This does not improve the unrestricted lower bound.
