# Fixed-phase tail reordering cannot save a play

The [equal-length rewrites](residual15-reorder.md) removed the
expensive seam in 123 cases. Testing all 574 normalized boundary
cases, **none** has a shorter spelling by reordering the same
suffix blocks at their original entry phases. This holds with
all transition weights allowed, not just weights at most four.
Separately, if the class order is fixed to the original suffix
order, allowing *every* block to change its phase does not save a
play either. The second result ignores all attachment restrictions,
so adding those restrictions cannot turn it into an improvement.

There is no claim about changing both the order and the phases
at once, changing the retained prefix, or changing the set of blocks.

## Exact reorder test

Make a vertex for each suffix entry and one more vertex for the
fixed retained predecessor. An arc carries the exact weight from
the exit of the source block to the entry of the target, minus two.
The artificial edges from each suffix vertex back to the
predecessor instead cost zero. A tour of all the vertices reduces to
the required fixed-start, free-end path when that artificial edge
is removed. With (m) original rows, the original path costs
(m+2) in the shifted units, so test feasibility at (m+1).
The original path certifies feasibility at (m+2).

The program computes an assignment relaxation, checking the dual
inequalities and equality on the matching. If the assignment's
arcs form one cycle, they certify a feasible tour. Otherwise, each
proper cycle must send at least one arc outside its vertex set.
The minimum **reduced** cost of such an exit, summed over the
disjoint cycles, is an additional lower bound: the exit arcs
come from disjoint sets of rows. If the resulting bound is still
within budget, pick a proper cycle and branch by the first of its
matched arcs that the tour does not use, forcing earlier arcs in
that branch. This covers every tour, since none can use a proper
assignment cycle intact. At least one previously available arc
is disallowed at each recursive step.

## Fixed-order phase test

For each original class, list its seven rotations. Work backwards,
finding the least remaining transition cost conditional on each
of its seven entry phases. Try every first phase against the fixed
predecessor. This is exact for the fixed-class-order relaxation,
and its minimum also equals (m+2) in all 574 cases.

The replay checks the assignment search against brute force on 300
small matrices, at and below the brute minimum. Then it verifies
both thresholds on the real reorder cases, without a search cap.

```sh
g++ -O3 -std=c++17 verify-residual15-optimal-tail.cc -o optimal-tail
./optimal-tail
```
