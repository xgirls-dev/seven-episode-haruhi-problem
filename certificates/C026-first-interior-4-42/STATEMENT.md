# C026: First-interior (4,42) exclusions

In the cost-137 W102/V35 slice with the heavy chain at zero-based position 1 and light/heavy hole counts (4,42), at least **548,224 of 736,000 normalized disjoint exterior placements** admit no completion of the specified type.

- Regenerate the geometry: 35 arithmetic profiles, 2,048 normalized right exteriors, 10,321,920 tested relative joins, and 23,000 legal placement signatures.
- Group the 736,000 placements into 5,750 orbits. The legal placements in 4,281 orbits, totaling 547,968, miss a required class in the two-sided reachability check.
- Two distinct orbits that survive reachability, each accounting for 128 placements, are then ruled out by exact integer certificates. One conditions on forced rows and starting states. The other checks 37 consecutive pairs across the full 74-row continuation, without a starting-state split.

From this directory, run `sha256sum -c SHA256SUMS && python3 verify.py` with Python 3 and Node.js. It regenerates the geometry and verifies both exact certificates without an optimizer. The reported totals are for this slice only, not a proof that every placement in the slice is impossible or a stronger lower bound for the unrestricted problem.

The [reduction and scope](../../research/dot/residual17-w102-315-first-interior.md) and [direct paired certificate argument](../../research/dot/residual17-w102-315-interior-4-42-direct-pair-sample.md) explain the mathematical interpretation.
