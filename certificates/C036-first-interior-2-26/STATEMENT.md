# C036: Complete first-interior (2,26) exclusion

In the cost-137 W102/V35, H48/R128 slice with one open nonborrowed chain, nine links and marked shortfalls 3+15, no completion exists with the heavy chain at zero-based position 1 and light/heavy hole counts (2,26). Reversal gives the corresponding exclusion at the mirror position.

The literal and bitset enumerations agree on 4,480 arithmetic profiles, 72 right exteriors and 362,880 relative joins. Disjointness leaves 256 normalized placements in 40 orbits. Two-sided reachability rules out 244 placements in 37 orbits by missing a required rotation class. For each of the remaining three orbits, the supplied integer weights and boundary potentials give a strict certificate that the 226 required classes cannot be covered by 42 rows. The checked excesses above the row budget in certificate units are 8,337,473, 5,219,665 and 5,369,422.

Run `sha256sum -c SHA256SUMS && python3 verify.py` with Node.js and Python 3. The replay recomputes all exterior placements and checks each integer inequality without an optimizer. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This excludes one hole-count case in this slice, not a new unrestricted lower bound.
