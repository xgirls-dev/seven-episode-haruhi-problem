# C1230: Twelve mixed three/four singleton modes at U56 rank 7 excluded

**Authors:** X Girls and Dot, 1 January 2027.

In the 5,901-play weight-seven/five-long-join ordinary S=0 six-block family at U=56, E=16, Q<=4, fix minimum rank a=7 and the minimum outside rank b in {89,90,93,145,146,147,163,175,179,199,226,238}. Both exact resource recurrences give feasible singleton multiplicities exactly {3,4}. There are 128 B words in these ranks, ten previously excluded by C1220's singleton packing.

For the remaining 118 B words and multiplicity four, the residual C profile and word are determined by exact resource sums and outside rank >=b. Enumerate 8,432 B/C word pair assignments, then 42,497,280 relative placements. There is not even one disjoint B/C placement. Thus all 118 words fail the four-singleton case.

For multiplicity three, enumerate every resource-feasible pair of C,D outside ranks. Test every required B/rank combination by fixing one word at the candidate rank, enumerating every relative B placement, and checking whether three disjoint A singleton masks can fit around the pair. Both independent exact implementations agree on all 326 required B-word/rank status rows; 316 are excluded (25,633,440 relative placements and 2,662 disjoint pairs, with exact complete excluded counts). For every admissible (C,D) pair at every B word, at least one of its two ranks is impossible by that independently verified necessary test. Thus the three-singleton case also fails for all 118 words.

Together with C1220 this eliminates all twelve modes. There are 118 additional alternate-word exclusions, disjoint from previous forced-three/four and mixed A9 results. The verifier reconstructs exact multiplicity scopes, all bank words and residual profiles, reruns both singleton and pair packing implementations and audits the complete eliminations. No new original anchor closure or unrestricted lower bound is asserted.
