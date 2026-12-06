# C071: Complete first-interior (16,26) exclusion

In the cost-137 W102/V35, H48/R128 slice with one open nonborrowed chain, nine links and marked shortfalls 3+15, no completion exists with the heavy chain at zero-based position 1 and light/heavy hole counts (16,26). Reversal excludes the corresponding mirror case.

The literal and bitset traversals agree on 836 arithmetic profiles and 896 right exteriors. None of the 13,547,520 relative left/right exterior joins is disjoint in rotation classes. A valid completion would require such a join, so there are no middle-row placements to test.

From a full checkout, run `sha256sum -c SHA256SUMS && python3 verify.py` here with Python 3 and Node.js. The verifier rebuilds the complete exterior census without an optimizer. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This does not improve the unrestricted lower bound.
