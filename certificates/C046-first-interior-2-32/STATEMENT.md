# C046: Complete first-interior (2,32) exclusion

In the cost-137 W102/V35, H48/R128 slice with one open nonborrowed chain, nine links and marked shortfalls 3+15, no completion exists with the heavy chain at zero-based position 1 and light/heavy hole counts (2,32). Reversal excludes the corresponding mirror case.

The literal and bitset traversals agree on 9,044 arithmetic profiles, 8,148 right exteriors and 42,678,720 relative joins. The 149,316 disjoint normalized placements give 20,797 raw signatures in 11,438 orbits. Two-sided reachability excludes 53,844 placements in 5,029 orbits. Of those that remain, 568 same-mask group proofs cover 37,032 placements in 2,492 orbits, and 3,917 individual proofs cover the other 58,440 placements. Each compact integer proof shows that 54 rows cannot cover all 292 required classes.

Run `sha256sum -c SHA256SUMS && python3 verify.py` with Node.js and Python 3. The verifier reuses the pinned cached collector and exact phase checkers from C043. It does not need an optimizer. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This does not improve the unrestricted lower bound.
