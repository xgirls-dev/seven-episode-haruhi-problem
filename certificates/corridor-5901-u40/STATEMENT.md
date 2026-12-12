# A 5,901-play candidate needs corridor deficit at least 40

**Claim.** In the [exact corridor decomposition](../../research/dot/README.md#november-28-2026-exact-corridor-accounting)
of a shortest seven-symbol superpermutation of length at most 5,901,
$U\ge40$. In particular there are at most ten corridors of length
at least three. The unrestricted length bound stays at 5,901.

## Partition by length and excess

Write $R=L-5046$, $g=4305-5R$ and $E=U-g$.
The [block inequality](../corridor-blocks/STATEMENT.md) gives
$E\ge0$. Suppose $U\le39$.

* For $R\le853$ we already have $g\ge40$.
* For $R=854$, $g=35$ and $0\le E\le4$. The first search below
  includes the extra control $E=5$. The [low-cost reduction](../corridor-excess-five/STATEMENT.md)
  needs only the open path, ordinary rings and rotors here.
* For $R=855$, $g=30$ and $0\le E\le9$. The [two earlier
  enumerations](../corridor-excess-five/STATEMENT.md) exclude $E\le5$.
  For $6\le E\le9$ the [exceptional-cycle and rank
  check](../corridor-rank-nine/STATEMENT.md) leaves only a path
  with mutually disjoint blocks, ordinary rings and rotors.
  The second search below covers every such path.

These steps include the shorter lengths without relying on an external
length exclusion.

## Path search

In this remaining family let $K$ count rotors, $D$ long joins, $t$
length-four joins and $r$ repetitions within the blocks. The sums of
block deficits and excesses satisfy

$$
\sum d=U,\qquad \sum e+5t+K=E,\qquad
C=6R-5028-U-q-6(D+t)-7(K+r)\ge0.
$$

The block census allows both B and $q$ seams and prices internal
repetitions. At most one T4 is affordable. The class-count identity
is $|P|+29K+5C=720$ for the path mask $P$.

Use the [same anchor search](../../research/dot/corridor-paths.cpp)
as at excess five. For an excess range starting at $a$, the maximum
possible number of blocks is
$n=1+\lfloor(6R-5028-g-a)/6\rfloor$. Give each block score
$4(d-e)-b$, with $b=\lfloor(4g-1)/n\rfloor$. The total score is
at least $4g-bn>0$. Anchor at the block after the last minimum of
the cumulative score. Every right prefix has positive score and
every extension measured leftward from the anchor has nonpositive
score. These conditions specify the anchor uniquely.

The search charges the least possible final deficit and all already
incurred costs to bound the join count. At the right endpoint the score
must be at least the final score, so the possible join count also gives a
lower bound at this turn. That bound is never imposed on partial left
extensions. Every allowed next block is walked in its actual phase
and an internal repetition is charged exactly as in the bank.
A preliminary experiment with an invalid partial-left shortcut was
discarded before the final runs, as described in the low-cost check.

| $R$ | $E$ | $n$ | $b$ | Left visits | Right visits | Budget-admissible paths |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 854 | 0–5 | 11 | 12 | 1,729,433 | 50,886 | 0 |
| 855 | 6–9 | 12 | 9 | 454,656,392 | 41,543,979 | 0 |

No fill assumptions are required after these two enumerations. There
is no time or node limit. Finally the [resource
identity](../../research/dot/u25-global-5902-coverage.md) gives
$U+6D\le102$, hence $D\le10$. At ten joins, at most two units
remain for all other charges and deficit above 40. In particular,
all ten are T3, $S=0$ and $C+q\le2$.

## Replay

Use LF checkout, Python 3.10+, Node.js and a C++20 compiler with
GNU headers. From the repository root run

```sh
python -B certificates/corridor-blocks/verify.py
python -B certificates/corridor-excess-five/verify.py
python -B certificates/corridor-rank-nine/verify.py
python -B certificates/corridor-5901-u40/verify.py
```

The last command alone reconstructs both path searches in the table.
Set `CXX` to choose the compiler.
