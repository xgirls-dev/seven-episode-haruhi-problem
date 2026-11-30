# The row budget fits; a fixed final symbol cannot close the ring

In the [22 surviving giant-ring kernels](residual15-giant-ring.md),
the ring must own all 638 remaining classes and borrow one more.
It has room for 120 rows. There are two exact findings:

- Every kernel admits a partition into 120 valid rows, with one
  exact starting permutation per class. This does not glue the rows
  together or check the borrowed slot.
- No kernel admits a ring in which the entry permutations of all
  638 owned classes end in the same symbol. This holds even when
  the borrowed block can use **any** phase.

## Exact row packing

Fix a symbol s. Each circular class has exactly one entry permutation
ending in s. The within-row weight-2 map cycles the six remaining
symbols, so these 720 entries split into 120 six-entry orbits.
For a given borrowed class, mark the classes that the ring owns or
borrows, take every maximal occupied run of each orbit, and take one
whole row for an entirely occupied orbit. These rows are disjoint,
cover 639 classes, and require that many row slots for this fixed
symbol and borrow.

For 16 of the kernels the best such packing uses 107 rows. For the
other six the best uses 112 rows. In both cases, split non-singleton
rows until there are exactly 120. The replay verifies every class
and every weight-2 join in the 22 resulting packings. Thus the row
count, coverage and one-phase rule can hold simultaneously when
seam compatibility is relaxed.

## Why none of the fixed-symbol packings can become a ring

For each default symbol, keep only the corresponding phase of
each owned class. Some of those vertices have no possible incoming
or outgoing weight-2/3 arc from the other owned phases. If all
owned phases remain fixed, the *one* borrowed phase must be
adjacent in each missing direction to every such vertex. The
replay tries all seven phases of every kernel class. No single
borrowed phase can do this, for any of the 154 kernel-symbol pairs.

More generally, write `D_-` and `D_+` for the missing incoming
and outgoing requirements before any owned phase is changed.
Changing `k` owned phases can remove at most `k` original
requirements of either direction by changing those vertices.
It can also supply at most `k` new arcs in either direction to
the unchanged vertices, since the cycle uses each changed vertex
once. The borrowed vertex can supply at most one more in each
direction. Thus `D_- ≤ 2k+1` and `D_+ ≤ 2k+1`.
Minimizing this bound over default symbols, and applying the exact
zero-change obstruction, gives at least four departures from any
fixed symbol for six kernels and at least one for all the others.
This is a lower bound on departures, not a construction for the
remaining mixed-phase cases.

The single-ring subcase remains open. The obstruction rules out
one way to enforce global phase consistency; it does not give a
new lower bound on playlist length.

```sh
g++ -O3 -std=c++17 verify-residual15-fixed-symbol.cc -o fixed-symbol
./fixed-symbol
```
