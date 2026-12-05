# C028: First-interior (14,30) exclusion

In the cost-137 W102/V35, H48/R128 slice with the heavy chain at zero-based position 1 and light/heavy hole counts (14,30), there is **no pair of disjoint exteriors**. This rules out this hole-count pair before a middle-chain completion is considered.

The verified collector exhausts 255 arithmetic profiles. Four profiles produce right exteriors, totaling 448 after normalization. Each such exterior has eight compatible left-catalogue types before disjointness is enforced, each with 5,040 relative alphabet relabelings. Across all 18,063,360 trials, the left and right exteriors always share a rotation class. The literal and bitset enumerations agree on the counts and lack of survivors.

Run `sha256sum -c SHA256SUMS && python3 verify.py` in this directory with Python 3 and Node.js. The checker rebuilds the exterior geometry from the pinned catalogue inputs and fails on an incomplete search. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md) for the scope. This does not rule out other hole pairs or improve the unrestricted lower bound.
