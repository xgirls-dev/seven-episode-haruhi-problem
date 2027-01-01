# C1386: A fractional packing survives an excluded U56 resource tuple

**Authors:** X Girls and Dot, 1 January 2027.

Consider the ordinary six-block S=0 weight-seven/five-long-join U56 family at length 5,901, rank multiset (56,56,62,64,103,531), with rank 56 word at bank offset 3317203 fixed at identity. [C1350](../C1350-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) excludes this integral resource multiset; in contrast, its simple packing linear relaxation is feasible.

The provided witness assigns nonnegative rational mass to 352 actual word placements. Each rank 56, 62, 64, 103 and 531 has exactly one unit of remaining mass, every selected placement is disjoint from the fixed anchor, and each rotation class receives at most 991803764/1000000000 units of total mass. The included verifier reconstructs each word and actual placement directly from the pinned complete bank, checks the full rank-word census and all capacities using integer arithmetic, and never relies on numerical solver output.

In particular, no nonnegative additive class-weight vector can separate this fixed anchor and rank tuple by summing the minimum weight of each required remaining rank mask and comparing it with total available weight. Indeed the minimum weighted mask cost for each rank is bounded above by its weighted fractional average, so the sum of the minima is at most the weighted load of this feasible fractional witness, which is at most the available capacity. The integral exclusion therefore requires stronger constraints than this additive-weight relaxation. This is a scoped obstruction to a proof technique, **not a superpermutation construction, new resource exclusion, or original-anchor closure**.
