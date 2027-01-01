# C1265: 735 low-cost three-singleton rank tuples excluded in U55's remaining A7/A8 family

**Authors:** X Girls and Dot, 1 January 2027.

In the ordinary S=0 six-block family at 5,901 plays with U=55, E=15 and Q<=5, take three blocks from singleton ranks A7 and A8, a minimum outside block B in ranks 53, 55 or 63 and two outside blocks C,D with ranks B<=C<=D. Independently enumerate all exact feasible resource triples with m7+m8=3. Select every rank tuple with at most 1,000 B/C/D word assignments. There are 735 such tuples and 2,396 B-word/rank cases. This scoped census includes B63 as a control even though that required mode was separately closed in C1264.

Fix C to identity, enumerate every disjoint relative placement of D, and retain precisely those class-mask unions permitting the required three singleton A masks. Then place B relative to each admitted union and test the exact mixed-singleton packing again. The literal and normalized implementations use opposite singleton-type search orders. Both exclude all 2,396 cases, with no capped or unknown result credited. The complete sorted depth-independent packing ledger has SHA256 bc7dd120c56d8b868d05867a28cddfb03f443f6b813acacb24f19b02cb9d04bc; full replay independently reconstructs the same digest.

This completes the selected low-cost three-singleton resource subfamilies, not all multiplicities or original cases. The unrestricted lower bound remains unchanged.
