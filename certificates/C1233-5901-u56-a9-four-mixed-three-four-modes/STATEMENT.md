# C1233: Four additional mixed three/four singleton modes at U56 rank 9 excluded

**Authors:** X Girls and Dot, 1 January 2027.

In the 5,901-play weight-seven/five-long-join ordinary S=0 six-block family at U=56, E=16, Q<=4, fix minimum rank a=9 and minimum outside rank b in {159,161,215,226}. Both exact resource recurrences give feasible singleton multiplicities exactly {3,4}. There are 58 B words in these ranks, 24 previously excluded by C1220.

For the remaining 34 words and multiplicity four, enumerate 52,724 admissible B/C word pairs and 265,728,960 relative placements. The 534 disjoint B/C pairs have no full packing of four A masks. Both exact implementations compare byte-for-byte.

For multiplicity three, the exact B/rank necessary test covers 398 required rows; 396 are excluded, with 65,177,280 complete relative comparisons and 14,724 disjoint pairs. Both independent implementations agree on every status, and the exact excluded counts match. For each of the 34 B words, every resource-admissible C,D rank pair has at least one impossible side. Thus all 34 words also fail count three.

Combined with C1220, all four outside modes are excluded, adding 34 alternate-word exclusions disjoint from C1223–C1231. No new original minimum-anchor closure or unrestricted lower bound is asserted. The verifier rebuilds resource choices and word census, independently checks the prior singleton exclusions, and replays both pair and full four-A packing implementations.
