# C1236: All remaining forced-two A7 outside modes excluded at U56

**Authors:** X Girls and Dot, 1 January 2027.

For the ordinary S=0, weight-seven/five-long-join, six-block family at U=56 and 5,901 plays, let the minimum rank be the singleton A7 and minimum outside rank be one of B113, B133, B136, B165 and B170. The exact resource recurrence forces two copies of A7 in each of these modes. Together the five B ranks contain 45 words, all included. Enumerating the three further outside profile ranks C,D,E in either order yields exactly nine resource tuples.

For each B word and each outside rank required by a resource tuple, enumerate disjoint B/other relative placements and test whether two disjoint A7 masks can fit in their complement. Both independent implementations agree on all 143 status rows and exact excluded checks. Two B words have no surviving tuple. The remaining 87 word/tuple rows require 159 distinct checks of B against two of C,D,E.

For these checks, the independent normalized and literal algorithms exhaust relative placements of the selected outside pair, deduplicate their disjoint unions compatible with two A masks, then enumerate B's placements relative to each union. Across 15 rank pairs, 15,372,000 relative placements give 7,890 disjoint pairs and 3,724 deduplicated compatible unions. Of 159 B/pair checks, 117 fail; their 119,327,040 relative checks give 3,756 disjoint triples but no complete packing with two A masks. Both implementations agree byte-for-byte. Every one of the 87 residual resource tuples contains at least one excluded pair.

All 45 B words and all five modes are excluded. This is a new alternate-word result, not an original-anchor closure or an unrestricted lower bound.
