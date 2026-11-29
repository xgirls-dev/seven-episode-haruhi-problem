# Can a giant ring fit around the surviving kernel?

This is the single-ring subcase of retained weight 88 and value 38,
with five full rows and no weight-4 link in the retained kernel.
The [residual classification](residual15.md) fixes the omitted part
to be the 52-class dear suffix with exit `6213540`, with no omitted
ordinary attachment. Combining it with the 30 retained kernel blocks
fixes 82 classes. The [free-end test](residual15-whole-kernel.md) leaves
22 of the 24 normalized kernels.

The sole retained ring item then has weight 88 and value 33. The
ring itself, before the non-dear item shifts, has 81 holes and
value 39, hence 120 rows and 639 blocks. It owns the 638 classes
outside the kernel and borrows one kernel class. This is the
H0b/H1-to-R accounting in [Halfar's model][half].

## Necessary phase connectivity

For a fixed kernel, allow all seven phases of every owned ring
class. Of the kernel's 82 classes, allow only one chosen phase of
one candidate borrowed class. Add a directed arc from phase P to
phase Q if the overlap from P's block exit to Q's entry has exact
weight 2 or 3 and their classes are distinct. These are the
within-row transitions and the seam transitions of a light ring.

A ring realizing that borrowed phase would be one directed cycle
in this graph. Thus its borrowed phase must have an incoming and
outgoing arc, and its strongly connected component must contain
at least one phase of each of the 638 owned classes. To check this
last condition it is enough to walk forward and backward from
the borrowed phase and intersect the marks on the **literal
entries** before projecting to rotation classes.

The test deliberately does not assume that the borrowed phase is
compatible with the actual attachment slot. It also does not require
one phase per owned class in the reachability witnesses, one single
cycle, or the 120 rows. Those relaxations are why failure excludes
a choice but a pass does not construct a ring.

| Result | Borrowed-phase choices |
|---|---:|
| Tested across 22 kernels | 12,628 |
| Rejected by no incoming or no outgoing arc | 3,168 |
| Additional failures of component coverage | 4 |
| Pass the necessary test | 9,456 |

All 82 borrowed classes in each of the 22 kernels have at least one
phase left. So this does not reject a complete kernel or close the
single-ring subcase. Enforcing one compatible phase per class,
the attachment slot and the row budget is the remaining problem.

```sh
g++ -O3 -std=c++17 verify-residual15-giant-ring.cc -o giant-ring
./giant-ring
```

[half]: https://github.com/jhalfar/superpermutations/blob/be136d24541c5e317b04ebe11cfb0b27111df626/proofs/n7_5901/PROOF_5901.md#24-items
