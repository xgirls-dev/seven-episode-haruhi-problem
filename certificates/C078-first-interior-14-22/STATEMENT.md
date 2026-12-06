# C078: Complete first-interior (14,22) exclusion

In the cost-137 W102/V35, H48/R128 slice with one open nonborrowed chain, nine links and marked shortfalls 3+15, no completion exists with the heavy chain at zero-based position 1 and light/heavy hole counts (14,22). Reversal excludes the corresponding mirror case.

The literal and bitset traversals agree on 6,198 arithmetic profiles and 580 right exteriors. None of the 23,385,600 relative left/right exterior joins is disjoint in rotation classes. A valid completion would require such a join, so there are no middle-row placements to test.

From a full checkout, run `sha256sum -c SHA256SUMS && python3 verify.py` here with Python 3 and Node.js. The verifier rebuilds the complete exterior census without an optimizer. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This closes the last open heavy-22 pair in the stated slice. The other eight are covered by the legacy first-interior replay, C032, C033, and [C077](../C077-first-interior-heavy-22-five/STATEMENT.md). The unrestricted lower bound is unchanged.
