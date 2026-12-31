# C1091: Streamed three-outside-A packing excludes three additional B ranks at U55

**Authors:** X Girls and Dot, 31 December 2026.

For the 5,901-play, weight-seven, five-long-join, U55, S=0 open-path family with minimum profile rank A in [7,8], the minimum rank outside A cannot be 176,237,247. The same resource-count and exact disjoint six-mask packing reduction as C1089 applies. Every feasible resource tuple has three or four singleton A words among the six blocks, with one fixed B word and one or two additional C/D words from the complete profile census in cases.tsv.

Here the bank of possible C/D words is too large to retain all relabeled masks. For a fixed normalized B word, enumerate every relative relabeling of B and test disjointness against each normalized C/D word. Transform only surviving C/D masks back to B's coordinates, deduplicate identically placed masks, and retain those exact compatible sets. This is equivalent to checking all labelings of C/D against the fixed B, and includes every possible placement. A second checker directly traverses B from all states and applies the inverse label transformation to C/D; the two checkers independently agree on all retained disjoint-pair counts. Exact A-mask packing checks the remaining complement.

All 58 resource tuples and 58 B words were fully audited, no caps or unknowns. The independent resource recurrence reconstructs every possible count pair and C/D profile tuple **before** crediting the result. The independent literal-stream replay rejects all B words. These three B ranks are additional scoped exclusions, not original-anchor closures or an unrestricted lower bound. Verify using the pinned or rebuilt bank and both complete enumerations.
