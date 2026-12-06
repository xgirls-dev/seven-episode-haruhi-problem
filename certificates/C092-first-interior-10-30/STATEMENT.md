# C092: Complete first-interior (10,30) exclusion

Scope: cost-137 W102/V35, H48/R128, one open nonborrowed chain, nine links and marked shortfalls 3+15. The heavy chain occupies zero-based position 1, and the light/heavy hole counts are (10,30). Reversal excludes the corresponding mirror case.

The literal and bitset traversals agree on 2,307 arithmetic profiles, 3,712 right exteriors, and 71,124,480 attempted relative exterior joins. The 62,848 disjoint joins reduce to 1,870 orbits. Two independent reachability traversals exclude 38,000 placements in 1,359 orbits. Exact integer bounds on the 50-row budget exclude all remaining 24,848 placements in 511 orbits.

We store one receipt per occupied-class mask. In 99 masks one receipt was found on a union of suffix graphs. The verifier projects those weights to every individual suffix graph and independently checks the exact bound on each of the 511 orbits. It does not trust the union solve or call an optimizer.

From a full checkout run `sha256sum -c SHA256SUMS && python3 verify.py` here with Python 3 and Node.js. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This certificate covers only (10,30); the unrestricted lower bound is unchanged.
