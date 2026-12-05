# C039: Complete first-interior (4,26) exclusion

In the cost-137 W102/V35, H48/R128 slice with one open nonborrowed chain, nine links and marked shortfalls 3+15, no completion exists with the heavy chain at zero-based position 1 and light/heavy hole counts (4,26). Reversal excludes the corresponding mirror case.

The literal and bitset enumerations agree on 6,946 arithmetic profiles, 48 right exteriors and 241,920 relative joins. Only four normalized placements are disjoint, falling into two orbits of two placements each. In both orbits, two-sided reachability for the 42-row continuation misses a required rotation class. No optimizer is needed.

Run `sha256sum -c SHA256SUMS && python3 verify.py` with Node.js and Python 3. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This does not improve the unrestricted lower bound.
