# C037: Complete first-interior (0,28) exclusion

In the cost-137 W102/V35, H48/R128 slice with one open nonborrowed chain, nine links and marked shortfalls 3+15, no completion exists with the heavy chain at zero-based position 1 and light/heavy hole counts (0,28). Reversal excludes the corresponding mirror case.

The literal and bitset traversals agree on 4,480 arithmetic profiles, 104 right exteriors and 524,160 relative joins. The 416 disjoint normalized exterior placements give 73 raw signatures in 66 orbits. Two-sided reachability excludes 288 placements in 50 orbits because a required rotation class is missing. The supplied integer row and boundary weights exclude all 128 placements in the other 16 orbits: in each, the weight required to cover 248 rotation classes strictly exceeds the budget of 46 rows. The smallest exact excess is 19,892 certificate units.

Run `sha256sum -c SHA256SUMS && python3 verify.py` with Node.js and Python 3. The replay recomputes all placements and checks the integer inequalities without an optimizer. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This does not improve the unrestricted lower bound.
