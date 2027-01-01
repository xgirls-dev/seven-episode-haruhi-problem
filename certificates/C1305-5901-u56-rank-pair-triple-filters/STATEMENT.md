# C1305: U56 rank-pair and rank-triple incompatibility filters

**Authors:** X Girls and Dot, 1 January 2027.

In the pinned 5,901-play six-block ordinary U56 family, profiles are ranked by ascending complete bank-word count and then lexicographic (d,e,q). All 146 listed rank pairs and all 135 listed rank triples are impossible as mutually disjoint rotation-class masks. For a pair, fix a word at identity and check every relative symbol placement of every word of the other rank. For a triple, fix one word at identity and exhaust disjoint unions with a second rank and all placements of the third. Primary normalized relabeling and independent literal traversal agree on every listed exclusion, and no capped or unknown result is included.

For the six scoped minimum ranks 30,56,59,64,70,102, exact resource arithmetic yields 99,995 distinct ordered rank multisets (sorted nondecreasing, six blocks, d=56, e=16, q<=4). The complete ascending resource enumeration is independently checked by a descending unbounded-knapsack count, including each minimum rank exactly. The pair filter eliminates 8,057 distinct multisets; the triple filter eliminates a further 1,840. The remaining 90,098 are not necessarily realizable. This is partial resource coverage, not an original minimum-anchor or unrestricted lower-bound closure.
