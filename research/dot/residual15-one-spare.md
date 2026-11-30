# Two-symbol giant rings: exactly one spare row

Scope: the [cost-137 W88/V38 two-symbol giant-ring case](residual15-row-burden.md). The ring must cover 639 circular classes once, in one cycle with 120 concrete rows. This audit still allows any physical phase of the fixed borrowed class, without enforcing the actual borrowed slot. It starts from the 4,493 survivors of the previous row-and-seam audit.

## Exhaust where the spare row goes

The earlier matching witness partitions eligible weight-2 segments into disjoint groups. Each group's private keys can occur only in that group. The local subset-cover DP, run with the current concrete rows and legal weight-3 seams, gives a lower bound for each group. Select those cases in which the sum of these bounds is 119 at the final fixed point.

An actual ring uses exactly 120 rows. Therefore either one represented group uses one more row than its local minimum and all others meet their minima exactly, or one row lies outside the represented groups and all represented groups meet their minima exactly. Enumerate each possible destination for the extra row. This enumeration also includes groups for which no individual row needs extra room, since two individually allowed rows can together consume the spare.

For a particular allocation, a candidate row must fit its group's quota even after reserving enough rows to cover the keys it misses. A proposed seam forces two concrete rows; if they lie in the same group, reserve two rows and take the union of their covered keys when recomputing the residual bound. At most one outside row can be used, so two outside rows cannot form a seam. In each allocation:

- Repeatedly remove rows with no available predecessor or successor.
- If a group must choose exactly one row and every surviving option contains a class, remove that class from contention in all other groups. If two such groups both require a class, reject the allocation.
- If all surviving occurrences of a class lie in one group that may choose only one row, require that row to contain the class.
- Reject if a required class has no remaining row or a group's minimum cost now exceeds its quota.

The implications preserve any actual ring. They do not assume that two rows that pass endpoint tests are globally compatible.

## Final exact selection test

One allocation survived those reductions. It reserves the spare for the outside group and all 120 groups have quota one. On the remaining literal rows, solve a finite Boolean problem: choose exactly one row per group, cover each class exactly once, and demand a **chosen** predecessor and successor for every chosen row. This last condition still relaxes forming a single cycle, so unsatisfiability rules out a ring without any connectivity assumption.

The checker does not require an external solver. Selecting a row removes all alternatives sharing a group or class. A chosen row's unique possible predecessor or successor becomes forced; a class or group with a single option becomes forced. For every remaining unmet requirement it can branch on each possible way to fulfill it, using the smallest domain first. There were 15 search nodes; all ended in contradiction. A separate Z3 encoding gave the same unsatisfiable result. Exact cover alone, without the chosen-row seam conditions, was satisfiable on that allocation.

Validation: the spare-allocation relaxation was compared with literal directed-ring enumeration on 600 synthetic small problems; it retained all 226 examples that had a ring. The exact choice stage agreed with exhaustive selection on another 500 synthetic problems (145 feasible, 355 infeasible).

## Result

All **292** prior survivors whose final local bound was 119 are ruled out. The verifier checked all **35,037** spare allocations, with only the one allocation requiring the exact choice stage. This leaves 4,201 of the two-symbol triples surviving the accumulated checks. The unrestricted giant ring is not excluded, and no playlist-length bound changes.

```sh
node research/dot/verify-residual15-one-spare.js
```

An optional zero-based mask index (0 through 10) replays that mask by itself.
