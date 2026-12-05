# C043: Complete first-interior (0,32) exclusion

In the cost-137 W102/V35, H48/R128 slice with one open nonborrowed chain, nine links and marked shortfalls 3+15, no completion exists with the heavy chain at zero-based position 1 and light/heavy hole counts (0,32). Reversal excludes the corresponding mirror case.

The literal and bitset traversals agree on 9,554 arithmetic profiles, 6,124 right exteriors and 30,864,960 relative joins. The 58,792 disjoint normalized placements give 7,908 raw signatures in 5,098 orbits. Two-sided reachability excludes 15,722 placements in 1,845 orbits. For the remainder, 505 same-mask groups cover 20,792 placements in 1,394 orbits, and 1,859 individual proofs cover the other 22,278 placements. Each compact integer proof establishes that covering 292 classes requires more than 54 rows.

The two exterior traversals cache their placements separately by catalogue entry and starting permutation. This cache changes neither the search order nor its accounting. The verifier checks the resulting census and reconstructs the boundary potentials before checking every required integer inequality.

Run `sha256sum -c SHA256SUMS && python3 verify.py` with Node.js and Python 3. No optimizer is required. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This does not improve the unrestricted lower bound.
