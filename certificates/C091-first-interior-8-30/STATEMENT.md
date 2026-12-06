# C091: Complete first-interior (8,30) exclusion

Scope: cost-137 W102/V35, H48/R128, one open nonborrowed chain, nine links and marked shortfalls 3+15. The heavy chain occupies zero-based position 1, and the light/heavy hole counts are (8,30). Reversal excludes the corresponding mirror case.

The literal and bitset traversals agree on 4,488 arithmetic profiles, 2,200 right exteriors, and 34,151,040 attempted relative exterior joins. There are 21,488 disjoint joins, grouped into 986 orbits. Independent reachability traversals rule out 16,968 joins in 788 orbits because a required rotation class cannot be reached. Exact integer bounds on the 50-row budget exclude the remaining 4,520 joins in 198 orbits.

In a full checkout, run `sha256sum -c SHA256SUMS && python3 verify.py` here with Python 3 and Node.js. The replay uses no optimizer. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This certificate covers only (8,30); the unrestricted lower bound is unchanged.
