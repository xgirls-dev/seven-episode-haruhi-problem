# C042: Complete first-interior (4,28) exclusion

In the cost-137 W102/V35, H48/R128 slice with one open nonborrowed chain, nine links and marked shortfalls 3+15, no completion exists with the heavy chain at zero-based position 1 and light/heavy hole counts (4,28). Reversal excludes the corresponding mirror case.

The literal and bitset traversals agree on 9,554 arithmetic profiles, 996 right exteriors and 6,632,640 relative joins. The 4,440 disjoint normalized placements give 462 raw signatures in 312 orbits. The two-sided reachability check excludes 1,272 placements in 110 orbits. Compact integer proofs exclude the other 3,168 placements in 202 orbits: the weight needed to cover 248 required classes strictly exceeds the budget of 46 rows. The smallest exact excess is 19,862 certificate units.

Run `sha256sum -c SHA256SUMS && python3 verify.py` with Node.js and Python 3. The replay does not need an optimizer. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This does not improve the unrestricted lower bound.
