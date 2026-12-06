# C081: Complete first-interior (12,24) exclusion

In the cost-137 W102/V35, H48/R128 slice with one open nonborrowed chain, nine links and marked shortfalls 3+15, no completion exists with the heavy chain at zero-based position 1 and light/heavy hole counts (12,24). Reversal excludes the corresponding mirror case.

The literal and bitset traversals agree on 7,020 arithmetic profiles and 580 right exteriors. None of the 29,232,000 relative left/right exterior joins is disjoint in rotation classes. A valid completion would require such a join, so there are no middle-row placements to test.

From a full checkout, run `sha256sum -c SHA256SUMS && python3 verify.py` here with Python 3 and Node.js. The verifier rebuilds the complete exterior census without an optimizer. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). With [C079](../C079-first-interior-heavy-24-four/STATEMENT.md), [C080](../C080-first-interior-14-24/STATEMENT.md), [C032](../C032-first-interior-right-obstructions/STATEMENT.md), [C033](../C033-first-interior-right-obstructions/STATEMENT.md), and [C035](../C035-first-interior-4-24/STATEMENT.md), this closes all nine supported heavy-24 pairs in the stated slice. The unrestricted lower bound is unchanged.
