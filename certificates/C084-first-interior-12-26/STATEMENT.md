# C084: Complete first-interior (12,26) exclusion

In the cost-137 W102/V35, H48/R128 slice with one open nonborrowed chain, nine links and marked shortfalls 3+15, no completion exists with the heavy chain at zero-based position 1 and light/heavy hole counts (12,26). Reversal excludes the corresponding mirror case.

The literal and bitset traversals agree on 4,488 arithmetic profiles and 352 right exteriors. None of the 17,740,800 relative left/right exterior joins is disjoint in rotation classes. A valid completion would require such a join, so there are no middle-row placements to test.

From a full checkout, run `sha256sum -c SHA256SUMS && python3 verify.py` here with Python 3 and Node.js. The verifier rebuilds the complete exterior census without an optimizer. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). The remaining heavy-26 pair (10,26) is not covered here. The unrestricted lower bound is unchanged.
