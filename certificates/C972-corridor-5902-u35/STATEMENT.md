# A 5,902-play candidate needs corridor deficit at least 35

**Claim.** Every shortest seven-symbol superpermutation of length at most
5,902 has corridor deficit $U\ge35$ in the exact corridor decomposition.
This excludes four deficit values at length 5,902; it does not exclude
that length or change the unrestricted 5,901–5,905 interval.

## Reduction

Put $R=L-5046$, $g=4305-5R$, and $E=U-g$. The
[5,901 cutoff](../corridor-5901-u40/STATEMENT.md) handles $R\le855$.
For $R=856$, $g=25$. The [excess-through-five
certificate](../corridor-excess-five/STATEMENT.md) gives $U\ge31$.
Thus the new work is exactly $6\le E\le9$, or $31\le U\le34$.
The [exceptional-cycle and rank
certificate](../corridor-rank-nine/STATEMENT.md) leaves a single open
path of mutually class-disjoint blocks, plus ordinary rings and
possibly rotors. Repetitions within an individual block are allowed.

## Full open-path census

Use the [block bank](../corridor-blocks/STATEMENT.md) through excess
nine and the same [score and last-minimum
anchor](../corridor-5901-u40/STATEMENT.md#path-search) as at length 5,901.
The [path enumerator](../../research/dot/corridor-paths.cpp) tries every
case admitted by those bounds. It checks the remaining ordinary ring
and rotor budget and a necessary coverage condition. In any exact
completion, a rotor can meet the path in at most one class, and an
ordinary ring can meet the path in at most one class: two incidences
between those components would spend rank outside the blocks. If a
class outside the path cannot belong to any eligible ring or rotor
(the latter only when rotor budget is positive), no such completion
exists. The coverage filter permits more choices than an actual
completion, so failure is conclusive; no exact-cover search is
required when the output mask file is empty.

The complete search visits all 375,080 anchor entries. The table in
[expected.txt](expected.txt) records the directed budget-admissible
paths by $U$ and rotor count $K$. A path can appear in one count
without any feasible completion. Of **1,350** paths, **66**
are marked and **none** pass the coverage filter. All seven nonempty
rows have zero supported paths and zero distinct supported masks.

## Reproduce

From the repository root, with Python 3 and GNU C++20:

```sh
(cd certificates/C972-corridor-5902-u35 && sha256sum -c SHA256SUMS)
python -B certificates/C972-corridor-5902-u35/verify.py
```

The verifier checks the exact C++ sources, rebuilds and hashes the
bank, reruns the full census, compares every count including the
prefix visit totals, and requires an empty mask file. The recorded
run was partitioned by disjoint anchor ranges and, for slow anchors,
by disjoint first moves or first blocks. The replay uses the original
unsharded program, does not rely on the partitioner, and can take
tens of minutes on one core. The result is computer-assisted, not
a Lean proof.
