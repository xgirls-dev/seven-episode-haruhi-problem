# C088: Complete first-interior (10,28) exclusion

Scope: cost-137 W102/V35, H48/R128, one open nonborrowed chain, nine links and marked shortfalls 3+15. The heavy chain occupies zero-based position 1, and the light/heavy hole counts are (10,28). Reversal excludes the corresponding mirror case.

The literal and bitset traversals agree on 4,488 arithmetic profiles, 1,808 right exteriors, and 32,175,360 attempted relative exterior joins. There are 9,456 disjoint joins, grouped into 396 orbits. Independent reachability traversals rule out 7,416 joins in 323 orbits because a required rotation class cannot be reached. Exact integer bounds on the 46-row budget exclude the remaining 2,040 joins in 73 orbits.

In a full checkout, run `sha256sum -c SHA256SUMS && python3 verify.py` here with Python 3 and Node.js. The replay uses no optimizer. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This certificate covers only (10,28); the unrestricted lower bound is unchanged.
