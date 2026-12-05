# C034: Complete first-interior (0,26) exclusion

In the cost-137 W102/V35, H48/R128 slice with the heavy chain at zero-based position 1 and light/heavy hole counts (0,26), **none of the 40 normalized disjoint exterior placements** admits a completion of the specified type.

The literal and bitset traversals agree on the full exterior census: 2,032 arithmetic profiles, eight right exteriors in two profiles, and 40,320 relative joins. Exactly 40 placements survive disjointness. Quotienting the occupied rotation-class mask together with the left boundary gives ten orbits of four placements. In every orbit, two-sided reachability for the proposed 42-row continuation misses a required rotation class. No optimization step is needed.

From this directory, run `sha256sum -c SHA256SUMS && python3 verify.py` with Python 3 and Node.js. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md) for the scope. This does not improve the unrestricted lower bound.
