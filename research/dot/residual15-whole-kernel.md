# A free-end obstruction on the complete kernel

The kernel has two free ends, unlike the [anchored local tests](residual15-all-three-runs.md).
This gives a necessary condition that applies to the **whole** kernel,
with all hanging components left in place:

> In any shortest standard configuration, the transition from the
> last kernel block back to the first must cost at least as much as
> the most expensive join in the kernel.

Indeed, cut at any more expensive join and swap the two resulting
runs. The old ends become adjacent and the cut ends become free.
Every block phase remains unchanged, so each hanging component keeps
its exact owning block and attachment slot. The saving is exactly
the old cut weight minus the new closure weight. In particular, for
a kernel containing a weight-5 seam, endpoints with an exact overlap
of three or more symbols cannot occur in a shortest configuration.

For three runs, the same reasoning compares the cost of the two cut
joins with the two new joins for each run ordering, with no anchor
terms. This gives further necessary inequalities on the full kernel.

## What the test proves for the dear suffixes

Fix one of the six normalized dear suffixes. Generate the complete
earlier kernel backwards across the exact weight-5 join, assuming its
other row seams have weight 3 and it has at most six holes. Each row
has one to six blocks joined at weight 2; enforce physical class
disjointness over the entire kernel and suffix. At each possible
start of the kernel, test all two- and three-run orders with both
ends free. The checker independently spells any shorter alternative
and verifies the same literal block entries and rotations.

All six masks still permit a survivor at the old maximum row counts
for these hole counts: 5, 5, 9, 9, 13, 13 and 16. For zero holes
there are 212 maximum-row cases, of which 13 can be shortened.
At one hole, all 424 maximum-row cases survive.

The optional exact pass checks the 623 remaining zero- or one-hole
maximum-row candidates against **arbitrary** fixed-phase reorderings
of the whole kernel and suffix. The assignment search represents
the two free ends with a dummy vertex having zero cost in both
directions. It finds no further shortest-order obstruction there.
The five-row caps therefore do not improve even with arbitrary
reordering at fixed phases.

These tests ignore whether the remaining classes can be filled by
hanging components. A successful shortening rejects the kernel in
any valid attached configuration; a surviving kernel by itself says
nothing about existence of those attachments. This does not rule out
a whole length. The next missing constraint is compatibility of
the complete kernel with the remaining components, rather than a
larger local interval search.

```sh
g++ -O3 -std=c++17 verify-residual15-whole-kernel.cc -o whole-kernel
./whole-kernel
./whole-kernel --exact
```
