# C1242: 44 additional A7 mixed two/three/four alternate words excluded at U56

**Authors:** X Girls and Dot, 1 January 2027.

In the ordinary S=0 six-block path family at U=56 and 5,901 plays, take singleton minimum rank A7. The 44 B words explicitly listed in scope-keys.tsv have resource-feasible singleton multiplicities two and three, or two, three and four. These words are distinct from the previously excluded alternate-word scopes.

For every word and feasible multiplicity, first enumerate the available disjoint singleton masks around B in two independent implementations. For the surviving multiplicity cases, independently enumerate all remaining resource tuples in ascending and descending rank order, then apply B/other-rank pair packing and the full four-singleton test as appropriate. Every count-three and count-four case is excluded; 36 B words retain 52 count-two tuples.

For these tuples, enumerate all 100 distinct B-and-outside-pair combinations. Independent literal and normalized traversals agree exactly; every combination fails to fit two disjoint A masks in its remaining classes. Thus each residual tuple is impossible, and all feasible multiplicities of all 44 B words are excluded.

This is partial alternate-word progress, not an original minimum-anchor closure or global lower bound.
