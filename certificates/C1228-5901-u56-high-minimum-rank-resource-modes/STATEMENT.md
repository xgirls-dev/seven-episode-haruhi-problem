# C1228: Necessary high minimum-rank resource reductions at U56

**Authors:** X Girls and Dot, 1 January 2027.

In the 5,901-play six-block weight-seven/five-long-join ordinary S=0 path family at U=56, E=16, Q<=4, fix minimum profile rank a in the following set of 25 ranks: 30,31,32,34,35,37,39,56,59,60,61,62,64,65,66,70,72,102,103,104,106,112,127,128,129. Here profiles are ranked by ascending bank multiplicity, then lexicographically by their (d,e,q) tuples. An all-a path is resource-impossible in each scope. Thus there must be a least outside rank b>a. One B word at that rank can be selected as an alternate anchor.

For every a,b pair compute every possible positive multiplicity m of minimum-rank A blocks. The first exact recurrence fixes one B and m copies of the A profile, then chooses the remaining 5-m blocks from ranks >=b. The second independent recurrence chooses positive multiplicities of both A and B explicitly, then fills all other slots from ranks strictly greater than b. Both require exact d=56, e=16 and q at most 4. They agree in every case; the complete ordered table of 23,066 modes has 22,124 resource-impossible and 942 feasible entries.

The compact summary records feasible outside-rank modes, the total number of candidate B words and minimum-A multiplicity distributions for each a. The verifier independently rebuilds the actual bank profile index, checks the entire pinned bank and both resource recurrences, and validates the full table digest and exact scope. These are resource-mode exclusions, not original minimum-anchor exclusions or whole path-family closures. The feasible modes still require geometric checks.
