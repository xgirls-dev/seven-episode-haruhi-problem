# C085: Complete first-interior (10,26) exclusion

Scope: cost-137 W102/V35, H48/R128, one open nonborrowed chain, nine links and marked shortfalls 3+15. The heavy chain occupies zero-based position 1, and the light/heavy hole counts are (10,26). Reversal excludes the corresponding mirror case.

The literal and bitset traversals agree on 7,040 arithmetic profiles, 1,172 right exteriors, and 43,908,480 attempted relative exterior joins. There are 272 disjoint joins, grouped into 14 orbits. Independent reachability traversals rule out 80 joins in 6 orbits because a required rotation class cannot be reached. Exact integer bounds on the 42-row budget exclude the remaining 192 joins in 8 orbits.

In a full checkout, run `sha256sum -c SHA256SUMS && python3 verify.py` here with Python 3 and Node.js. The replay uses no optimizer. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This certificate covers only (10,26); the unrestricted lower bound is unchanged.
