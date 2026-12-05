# C045: Complete first-interior (4,32) exclusion

In the cost-137 W102/V35, H48/R128 slice with one open nonborrowed chain, nine links and marked shortfalls 3+15, no completion exists with the heavy chain at zero-based position 1 and light/heavy hole counts (4,32). Reversal excludes the corresponding mirror case.

The literal and bitset traversals agree on 7,040 arithmetic profiles, 6,752 right exteriors and 63,262,080 relative joins. The 201,944 disjoint normalized placements give 21,886 raw signatures in 9,710 orbits. Two-sided reachability excludes 77,676 placements in 5,263 orbits. Of those that remain, 521 same-mask group proofs cover 66,008 placements in 2,255 orbits, and 2,192 individual proofs cover the other 58,260 placements. Each compact integer proof shows that 54 rows cannot cover all 292 required classes.

Run `sha256sum -c SHA256SUMS && python3 verify.py` with Node.js and Python 3. The verifier reuses the pinned cached collector and exact phase checkers from C043. It does not need an optimizer. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This does not improve the unrestricted lower bound.
