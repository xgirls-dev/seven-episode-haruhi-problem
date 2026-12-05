# C041: Complete first-interior (2,30) exclusion

In the cost-137 W102/V35, H48/R128 slice with one open nonborrowed chain, nine links and marked shortfalls 3+15, no completion exists with the heavy chain at zero-based position 1 and light/heavy hole counts (2,30). Reversal excludes the corresponding mirror case.

The literal and bitset traversals agree on 9,554 arithmetic profiles, 4,084 right exteriors and 21,389,760 relative joins. The 37,452 disjoint normalized placements give 4,711 raw signatures in 3,032 orbits. Two-sided reachability excludes 10,184 placements in 1,084 orbits. Among the rest, 106 proofs using unions of possible boundary states for identical class masks exclude 6,720 placements in 459 orbits, and 1,489 individual proofs exclude the other 20,548 placements.

The remaining row budget is 50 for 270 required classes. Each compact certificate stores the weights of the classes, the inequality scale and the sum of the boundary potentials. The verifier reconstructs the missing potentials with integer difference constraints, then checks every row, seam and boundary inequality and the strict excess over the row budget. Grouping only adds allowed boundary states, so an exclusion for a group covers all its members.

Run `sha256sum -c SHA256SUMS && python3 verify.py` with Node.js and Python 3. No optimizer is required. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This does not improve the unrestricted lower bound.
