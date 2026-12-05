# C029: Complete first-interior (12,32) exclusion

In the cost-137 W102/V35, H48/R128 slice with the heavy chain at zero-based position 1 and light/heavy hole counts (12,32), **none of the 5,760 normalized disjoint exterior placements** admits a completion of the specified type.

1. Regenerate 255 arithmetic profiles, 512 normalized right exteriors and 22,901,760 relative joins. The literal and bitset traversals agree on the legal placements.
2. Quotient by the right-boundary relabeling action using both the occupied class mask and the left boundary. The result is 90 orbits of 64 placements. Two-sided reachability excludes 22 orbits (1,408 placements).
3. Reconstruct potentials from integer class weights and boundary allowances and verify every exact inequality for the remaining 68 orbits (4,352 placements). Every verified bound exceeds the 54-row budget.

Run `sha256sum -c SHA256SUMS && python3 verify.py` from this directory with Python 3 and Node.js. No optimizer is needed. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md) for the scope. This does not improve the unrestricted lower bound.
