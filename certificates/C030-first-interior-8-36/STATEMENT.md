# C030: Complete first-interior (8,36) exclusion

In the cost-137 W102/V35, H48/R128 slice with the heavy chain at zero-based position 1 and light/heavy hole counts (8,36), **none of the 331,264 normalized disjoint exterior placements** admits a completion of the specified type.

1. Regenerate 255 arithmetic profiles, 2,304 normalized right exteriors and 40,965,120 relative joins. The literal and bitset traversals agree on the 331,264 legal placements.
2. Quotient the placements by relabeling both the occupied rotation-class mask and the left boundary. There are 3,366 orbits with multiplicities 64 or 128. Two-sided reachability excludes 2,235 orbits, covering 217,856 placements.
3. Reconstruct potentials and check the exact integer inequalities for all 1,131 remaining orbits, covering 113,408 placements. Every bound exceeds the 62-row budget.

From this directory, run `sha256sum -c SHA256SUMS && python3 verify.py` with Python 3 and Node.js. No optimizer is needed. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This exclusion applies only to the stated case and does not improve the unrestricted lower bound.
