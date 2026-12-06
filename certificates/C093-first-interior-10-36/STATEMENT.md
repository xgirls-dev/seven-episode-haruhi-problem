# C093: Complete first-interior (10,36) exclusion

Scope: cost-137 W102/V35, H48/R128, one open nonborrowed chain, nine links and marked shortfalls 3+15. The heavy chain occupies zero-based position 1, and the light/heavy hole counts are (10,36). Reversal excludes the corresponding mirror case.

The literal and bitset traversals agree on 40 arithmetic profiles, 640 right exteriors, and 3,225,600 attempted relative exterior joins. The 124,160 disjoint joins reduce to 970 orbits. Two independent reachability traversals exclude 65,536 placements in 512 orbits. Exact integer bounds on the 62-row budget exclude all remaining 58,624 placements in 458 orbits.

This independently reconstructs the exclusion recorded as a separate checkpoint in the first-interior notes.

We store one receipt per occupied-class mask. In 104 masks one receipt was found on a union of suffix graphs. The verifier projects those weights to every individual suffix graph and independently checks the exact bound on each of the 458 orbits. It does not trust the union solve or call an optimizer.

From a full checkout run `sha256sum -c SHA256SUMS && python3 verify.py` here with Python 3 and Node.js. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This certificate covers only (10,36); the unrestricted lower bound is unchanged.
