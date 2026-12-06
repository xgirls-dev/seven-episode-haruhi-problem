# C086: Complete first-interior (6,28) exclusion

Scope: cost-137 W102/V35, H48/R128, one open nonborrowed chain, nine links and marked shortfalls 3+15. The heavy chain occupies zero-based position 1, and the light/heavy hole counts are (6,28). Reversal excludes the corresponding mirror case.

The literal and bitset traversals agree on 9,044 arithmetic profiles, 1,312 right exteriors, and 10,805,760 attempted relative exterior joins. There are 6,216 disjoint joins, grouped into 548 orbits. Independent reachability traversals rule out 3,208 joins in 337 orbits because a required rotation class cannot be reached. Exact integer bounds on the 46-row budget exclude the remaining 3,008 joins in 211 orbits.

In a full checkout, run `sha256sum -c SHA256SUMS && python3 verify.py` here with Python 3 and Node.js. The replay uses no optimizer. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This certificate covers only (6,28); the unrestricted lower bound is unchanged.
