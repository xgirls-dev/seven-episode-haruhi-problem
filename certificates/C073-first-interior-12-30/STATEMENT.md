# C073: Complete first-interior (12,30) exclusion

In the cost-137 W102/V35, H48/R128 slice with one open nonborrowed chain, nine links and marked shortfalls 3+15, no completion exists with the heavy chain at zero-based position 1 and light/heavy hole counts (12,30). Reversal excludes the corresponding mirror case.

The uncapped literal and bitset traversals agree on 914 arithmetic profiles, 960 right exteriors and 45,480,960 relative joins. There are 320 disjoint normalized placements, 20 raw signatures and 10 symmetry orbits. Two-sided reachability excludes 192 placements in 6 orbits. Four exact individual seam-potential certificates exclude the remaining 128 placements, without grouping. Replay reconstructs the exact partition and verifies the strict integer weight inequalities for the 50-row budget.

Run `sha256sum -c SHA256SUMS && python3 verify.py` with Node.js and Python 3. The replay does not use an optimizer. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This does not improve the unrestricted lower bound.
