# C087: Complete first-interior (8,28) exclusion

Scope: cost-137 W102/V35, H48/R128, one open nonborrowed chain, nine links and marked shortfalls 3+15. The heavy chain occupies zero-based position 1, and the light/heavy hole counts are (8,28). Reversal excludes the corresponding mirror case.

The literal and bitset traversals agree on 7,040 arithmetic profiles, 1,948 right exteriors, and 47,819,520 attempted relative exterior joins. There are 12,600 disjoint joins, grouped into 444 orbits. Independent reachability traversals rule out 3,968 joins in 168 orbits because a required rotation class cannot be reached. Exact integer bounds on the 46-row budget exclude the remaining 8,632 joins in 276 orbits.

In a full checkout, run `sha256sum -c SHA256SUMS && python3 verify.py` here with Python 3 and Node.js. The replay uses no optimizer. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This certificate covers only (8,28); the unrestricted lower bound is unchanged.
