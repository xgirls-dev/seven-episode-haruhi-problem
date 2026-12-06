# C089: Complete first-interior (12,28) exclusion

Scope: cost-137 W102/V35, H48/R128, one open nonborrowed chain, nine links and marked shortfalls 3+15. The heavy chain occupies zero-based position 1, and the light/heavy hole counts are (12,28). Reversal excludes the corresponding mirror case.

The literal and bitset traversals agree on 2,307 arithmetic profiles, 864 right exteriors, and 40,642,560 attempted relative exterior joins. There are 128 disjoint joins, grouped into 8 orbits. Independent reachability traversals rule out 64 joins in 4 orbits because a required rotation class cannot be reached. Exact integer bounds on the 46-row budget exclude the remaining 64 joins in 4 orbits.

In a full checkout, run `sha256sum -c SHA256SUMS && python3 verify.py` here with Python 3 and Node.js. The replay uses no optimizer. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This certificate covers only (12,28); the unrestricted lower bound is unchanged.
