# Two-symbol giant rings: conflicts between tight row groups

Scope: the cost-137 W88/V38 two-symbol giant-ring branch, starting from the 4,201 triples left by the [one-spare audit](residual15-one-spare.md). Each candidate requires exactly 120 concrete rows in one cycle, covering 639 circular classes once each. The audit uses the [group lower bounds](residual15-row-burden.md) at the final row-and-seam fixed point. It still does not enforce physical attachment of the borrowed slot.

## A monotone relaxation and its conflicts

Let (d_g) be the lower bound for the number of rows from disjoint segment group (g). Include one extra group containing all rows outside those groups, with lower bound zero. The lower bounds sum to (L). A ring with 120 rows can use more than (d_g) in at most (120-L) groups. Call those groups exceptional. Counting exceptional groups instead of actual extra rows is a relaxation: an exception may use an arbitrary number of rows.

The Boolean model selects concrete rows. It requires exactly one selected row covering each class, at least (d_g) rows from each group, and at least one selected compatible predecessor and successor for every selected row. It includes a guard for each group that caps it at its lower bound. No single-cycle assumption is necessary for a rejection, because every real ring satisfies these weaker conditions.

Start by enabling all the caps. If the model is unsatisfiable, ask for a subset of those caps that already suffices for the contradiction. Every actual ring must put an exception in that subset. At each step, take a known conflict that has not yet been hit, or ask the solver for another. Branch only on which member of that conflict is exceptional. Stop when the exception allowance is exhausted. A satisfiable relaxed selection or a timeout is **not** a rejection.

As a separate finite check, after an exclusion the script uses just the recorded conflict sets and checks that none can be hit simultaneously with an allowed-size set of exceptions. The hitting-set check agreed with brute force on 800 generated set families.

## Reproduce

The previous script can export the exact rows at a given final group bound. The Python replay uses the native Z3 library (`libz3.so.4`; there is no Python package dependency) and prints one JSON record per triple. Each record includes the outcome and the actual conflict sets. For example:

```sh
HARUHI_DUMP_BOUND=118 node research/dot/verify-residual15-one-spare.js \
  | python3 research/dot/verify-residual15-quota-cores.py - 30
```

Change `118` to `117` for the other full audit. The optional mask argument to the JavaScript script still applies. In ordinary mode, without the environment variable, the original one-spare audit is unchanged.

## Results

| Final lower bound L | Spare rows | Triples tested | Triples excluded |
|---|---:|---:|---:|
| 118 | 2 | 171 | 171 |
| 117 | 3 | 114 | 114 |

The remaining 3,916 two-symbol triples were not resolved by this audit. The unrestricted giant-ring branch and the overall playlist-length bound are unchanged.
