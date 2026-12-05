# C027: Complete first-interior (4,42) exclusion

In the cost-137 W102/V35 slice with the heavy chain at zero-based position 1 and light/heavy hole counts (4,42), **none of the 736,000 normalized disjoint exterior placements** admits a completion of the specified type. This completes the scoped exclusion started in [C026](../C026-first-interior-4-42/STATEMENT.md). It does not improve the unrestricted lower bound.

1. Regenerate the exterior geometry and its quotient into 5,750 orbits of 128 placements. A two-sided reachability check excludes 4,281 orbits (547,968 placements).
2. Exact integer inequalities exclude the rest: 1,230 via single-row weights, 195 via consecutive pairs of rows, and 44 via a forced-prefix and next-root partition. The last lane checks all 125 surviving roots after regenerating the two forced rows for each parent.
3. Check exact identity and disjointness of all exterior orbit keys, and require every orbit to be covered.

From this directory, run `sha256sum -c SHA256SUMS && python3 replay.py` with Python 3 and Node.js. No optimizer is required. The compressed proof data contain weights and boundary allowances, not a list of trusted conclusions. The verifier reconstructs potentials and checks the integer inequalities against regenerated geometry.

The [reduction and scope](../../research/dot/residual17-w102-315-first-interior.md) and [direct paired certificate argument](../../research/dot/residual17-w102-315-interior-4-42-direct-pair-sample.md) explain the mathematical interpretation.
