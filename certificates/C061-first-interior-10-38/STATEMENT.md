# C061: Complete first-interior (10,38) exclusion

In the cost-137 W102/V35, H48/R128 slice with one open nonborrowed chain, nine links and marked shortfalls 3+15, no completion exists with the heavy chain at zero-based position 1 and light/heavy hole counts (10,38). Reversal excludes the corresponding mirror case.

The pinned exterior collector lists exactly two arithmetic profiles. The literal and bitset traversals agree that neither profile admits a right exterior: the searches take 400 and 16 collector work steps, respectively, and reach no exterior join. The case is therefore excluded before any middle-row search. There are no flow certificates to check.

From a full checkout, run `sha256sum -c SHA256SUMS && python3 verify.py` in this directory with Python 3 and Node.js. The verifier rebuilds the complete exterior census without an optimizer. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This does not improve the unrestricted lower bound.
