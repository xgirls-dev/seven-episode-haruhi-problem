# C035: The first-interior (4,24) right-exterior obstruction

In the cost-137 W102/V35, H48/R128 slice with one open nonborrowed chain, nine links and marked shortfalls 3+15, put the heavy chain at zero-based position 1. If the light and heavy chains have respectively 4 and 24 holes, none of the 4,480 arithmetic profiles admits a legal right exterior. The reversal counterpart is excluded by reversing the entire configuration. This excludes one hole-count case in this fixed slice, not a playlist length or a new global lower bound.

The right exterior consists of slots 2 through 9, joined by weight-4 links. Relabel episodes to fix its first permutation to `0123456`. Any full completion must have a right exterior that does not repeat a rotation class. The replay enumerates the ordered chain profiles from the pinned interval caps, then tests every right block by literal marking and by bitsets, rejecting every repeated class. Both modes agree on 110,675 search visits, zero right exteriors, and no capped search. The literal traversal only inspects candidates with the requisite three-episode overlap and checks their exact edge weight. It does not use cached results from neighboring cases.

Run `sha256sum -c SHA256SUMS && python3 verify.py` with Python 3 and Node.js. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md).
