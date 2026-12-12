# Exceptional cycles and excess rank through cost nine

Let $R=L-5046$ and $E=U+5R-4305$ with the notation of the
[block census](../corridor-blocks/STATEMENT.md). For every
$855\le R\le858$ and $6\le E\le9$, **a shortest solution would
consist of one open path with disjoint blocks, ordinary rings and
possibly rotors, with all incidence rank spent inside the blocks**.
A repeated class inside a single block is still allowed.

This eliminates the other cases. The proof needs no exact-cover
solver. The [lower range](../corridor-excess-five/STATEMENT.md)
already treats $0\le E\le5$.

## Why these cases suffice

Open the path at every join of length at least three. Keep its
individual block excesses $e$ including internal repetitions.
Every remaining unit of incidence rank costs six. This includes
a class appearing in two blocks of the path. A rotor costs one,
and the only cycles besides rotors and ordinary rings cost at
least six. The following list is exhaustive.

* An O/$q$ cycle costs $6+2d+6r$. At this budget it has no
  repetition after the automatic seam merges and at most one
  strand one move short of full length. Start at that strand if
  present and follow full strands until a return or forbidden
  repetition. Only the two full strands joined by two $q$ seams
  close. They cover ten classes.
* Opening at an A or B seam leaves a block of cost at most eight.
  Literal A and B closure on the bank gives only the rotor at
  cost one and 31 other spellings. Among those 31 the
  (cost, deficit, count) triples are $(6,8,4)$, $(8,2,1)$,
  $(8,6,15)$ and $(9,18,11)$. All close at A.
* Opening at a long join of length $j$ removes $1+5(j-2)$ units.
  Thus every long join on such a cycle has length three. Construct
  a disjoint path of block excess at most three and test for an
  actual T3 return to the initial state.
* One further unit of rank may be used in place of the exceptional
  cycle. Either two blocks share one class or the path has disjoint
  blocks and this rank is available outside it.

Each case leaves **at most three** units for the remaining blocks and
rotors together. There is no room for a T4 join or another exceptional
cycle. The 220 block spellings through excess three have no internal
repetition. The [enumerator](../../research/dot/corridor-residual.cpp)
tries all eight T3 targets and every fitting next block at the
resulting state. A cycle is recorded before discarding endpoint
phases. The open path starts at 1234567 by relabeling. Its deficit
is at most $4305-5\cdot855+9=39$, as is that of a closed component.
The recursion allows every such prefix with at most one repeated class.

There are 7,680,483 disjoint prefixes and 1,520,016 with a repeated
slot, yielding 677,655 and 132,449 distinct class sets at fixed
deficit and block cost. For the three exceptional cycle families
there are 1, 31 and 2,030 normalized masks respectively before
taking all relabelings. Equal masks at the same cost and deficit
are interchangeable for the remaining necessary tests.

## Tests on the incidence graph

Let $P$ be the open path's class set, $Z$ that of an exceptional
cycle, $K$ the number of rotors and $C$ the number of ordinary rings.
Choose $K$ by subtracting the path and exceptional charges from $E$.
Generate all 5,040 relabelings of each normalized $Z$, deduplicating
at fixed family, cost and deficit. Discard pairs unless

$$5C=720-|P|-|Z|+1-29K$$

is nonnegative and divisible by five. This counts edges in a tree,
and also holds when $P$ and $Z$ are disjoint and meet later through
another piece.

In that tree $|P\cap Z|\le1$. A ring or rotor may touch $P$ only
once. Every class missed by the union of $P$ with all those eligible
rings and rotors must be in $Z$. When $P$ and $Z$ touch, any additional
piece must touch $P\cup Z$ at most once. Otherwise test both contacts
separately. Permit all 840 rings that pass the tests, and if $K>0$ all
such rotors out of 504. This overestimates the available pieces.
The new union must cover 720 classes. Finally, even if every eligible
piece is included, all classes must be reachable from $P$ by stepping
between classes on a common piece.

In the remaining rank cases put $r=1$ for a repetition across blocks,
zero otherwise. Then $5C=720-|P|-29K+1-r$. If $r=1$, allow only
pieces with at most one contact with $P$. Otherwise one additional
piece with two contacts is possible. No piece can have three.
The union with at most one such addition must cover all classes.

## Recomputed counts

| Case | Budget admits | Initial fit | Union covers | Still possible |
| --- | ---: | ---: | ---: | ---: |
| 0. O/$q$ | 163,800 | 0 | 0 | 0 |
| 1. A or B closure | 39,940,740 | 347 | 12 | 0 |
| 2. T3 closure | 1,525,169,310 | 175 | 0 | 0 |
| 3. Rank outside path | 65 | 0 | 0 | 0 |
| 4. Rank between blocks | 2 | 0 | 0 | 0 |

[All 80 rows](counts.txt) list $R,U$, case number, and the four
columns above. For pairs, the initial fit checks the path-only
missing classes and the contact count. For rank alone it checks
coverage before a possible double contact. All twelve
[pairs that cover](pairs.txt) occur at $R=858,\ U=24$ and fail
connectivity. Ten can reach only 714 classes and two only 708.
Each record contains the tag, $K$, the number of
reachable classes and both class sets as hexadecimal masks.
Bit zero is 1234567 and classes are in lexicographic order starting
with 1. A separate Python graph traversal checks every disconnection.

## Replay

From an LF checkout with Python 3.10+ and a GNU-compatible C++20
compiler, run

```sh
python -B certificates/corridor-rank-nine/verify.py
```

The verifier builds both C++ programs, reconstructs the 375,080
block spellings, checks the entire census and all surviving masks,
then independently builds the incidence graph for each of the twelve
pairs. There is no node or time limit. Set `CXX` to select the compiler.
