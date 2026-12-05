# C040: Complete first-interior (0,30) exclusion

In the cost-137 W102/V35, H48/R128 slice with one open nonborrowed chain, nine links and marked shortfalls 3+15, no completion exists with the heavy chain at zero-based position 1 and light/heavy hole counts (0,30). Reversal excludes the corresponding mirror case.

The literal and bitset traversals agree on 6,946 arithmetic profiles, 752 right exteriors and 3,790,080 relative joins. The 5,064 disjoint normalized placements give 897 raw signatures in 694 orbits. Two-sided reachability excludes 2,986 placements in 411 orbits. Integer row and boundary weights exclude all 2,078 placements in the other 283 orbits: the weight needed to cover 270 required rotation classes strictly exceeds the budget of 50 rows. The smallest exact excess is 19,844 certificate units.

Run `sha256sum -c SHA256SUMS && python3 verify.py` with Node.js and Python 3. The replay checks all placements and integer inequalities without an optimizer. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This does not improve the unrestricted lower bound.
