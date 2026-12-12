# No shortest word with corridor excess through five

**Result for the three shorter lengths.** Every shortest seven-symbol
superpermutation satisfies the applicable row below. The bounds include
marked seams, repeated slots and cycles.

| At most this many plays | Required corridor deficit $U$ |
| ---: | ---: |
| 5,901 | at least 36 |
| 5,902 | at least 31 |
| 5,903 | at least 26 |

The proof excludes total excess $E=U+5R-4305$ from zero through five for
$855\le R\le858$, where $R$ is the length minus 5,046. The last level
$R=858$ supplies an overlap with older results. This does not increase
the unrestricted numerical lower bound.

## Reduction

The [block inequality and census](../corridor-blocks/STATEMENT.md)
give $E\ge2(U\bmod2)$ without a deficit cutoff. For $R\le854$ this
alone excludes $U\le35$, since the only possible equality at 35
would have odd deficit and zero excess. At the other four levels,
$0\le E\le5$ gives $4305-5R\le U\le4310-5R$.

At most five units are available. Any extra incidence rank outside
the fixed pieces costs six. A repetition across long joins costs six.
The catalogue has no internal block repetition through cost five.
Therefore the incidence multigraph is a tree and the open path
has disjoint blocks.

A cycle with a long join costs at least six, as does a pure O/$q$
cycle. Any remaining cycle other than an ordinary six-ring must
close at an A or B seam after opening into a block of cost at most
four. Only the zero-deficit, 30-class rotor does, at cost one.
A long join in the open path costs $5(j-3)$ beyond its two blocks,
so the allowed lengths are three and, at most once, four.

Let $K$ count rotors, $D$ count all long joins, $t$ count length-four
joins and $C$ count ordinary rings. Thus

$$
\sum d=U,\qquad \sum e+5t+K=E,\qquad
C=6R-5028-U-q-6(D+t)-7K.
$$

Indeed the path mask has $30(D+1)+11U-6\sum e+5q$ classes. Each
rotor contributes 29 additional classes and each ordinary ring five.
The two enumerators check the resulting identity against every
accepted physical mask. In particular $D\le17$ in this entire range.

## Two enumeration orders

Both programs use the same 3,046 block spellings. They share state
geometry and the ring-union test. Their path recursions differ.

1. [Forward](../../research/dot/corridor-forward.cpp) normalizes the
   very first state, then spells each next block from its actual T3 or
   T4 target. A prefix tree tests each shared move sequence once.
   Every prefix with at most 35 deficit units is tested against each
   possible length. The search visits 207,150,648 full-block prefixes.
2. [Anchored](../../research/dot/corridor-paths.cpp) fixes $R$ and
   lets $g=4305-5R$. Put $n=1+\lfloor(6R-5028-g)/6\rfloor$ and
   $b=\lfloor(4g-1)/n\rfloor$. Give each block score $4(d-e)-b$.
   There are at most $n$ blocks and the sum of $d-e$ is
   $g+K+5t\ge g$, so the total score is positive. Start just after
   the last minimum of the partial sums. Every right prefix has
   positive score. After choosing the right endpoint, every
   accumulated extension to the left has nonpositive score.
   This is the [same uniqueness argument](../U24-all-joins/STATEMENT.md)
   with a different score. The room test grants the remaining blocks
   the most joins possible after charging only the already forced
   deficit, marked seams and penalties.

Both orders include both orientations. The anchored output is
relabeled to the first path state before comparison. An exploratory
version incorrectly applied a lower bound on the completed score
to partial left extensions. A partial score can recover at a later
step. That rule was removed and all final runs were repeated.
The two final programs agree on all counts and all 467 distinct
supported profiles, byte for byte.

## Results

| $R$ | $U$ | Directed paths over all $K$ | Pass union, before deduplication |
| ---: | ---: | ---: | ---: |
| 855 | 30–35 | 0 | 0 |
| 856 | 25–27 | 0 | 0 |
| 856 | 28 | 2 | 0 |
| 856 | 29 | 4 | 0 |
| 856 | 30 | 4 | 0 |
| 857 | 20–21 | 0 | 0 |
| 857 | 22 | 35 | 0 |
| 857 | 23 | 78 | 0 |
| 857 | 24 | 2,979 | 0 |
| 857 | 25 | 4,340 | 0 |

For the full breakdown including the $R=858$ controls, see
[counts.txt](counts.txt). The two enumerations cover 812,601 directed
paths in total. A ring or rotor touching the fixed path twice would
create a cycle. Allow all rings touching it at most once and, when
$K>0$, all such rotors. For $R\le857$ even this enlarged union always
misses a class.

At $R=858$, 668 directed paths pass the union. The [exact
solver](../../research/dot/verify-u22-fill.cpp) checks 395 distinct
no-rotor profiles in 20,204 nodes and 72 one-rotor profiles in 960
nodes. All fail. The maximum searches take 7,434 and 701 nodes
respectively. There is no node or time limit. The
[incidence-tree argument](../lemmas/six-cycle-fill.md) applies with
one parent and 29 children for a rotor.

## Replay

Use LF checkout, Python 3.10+, Node.js and a C++20 compiler with GNU
headers. From the repository root run

```sh
python -B certificates/corridor-excess-five/verify.py
```

The shorter replay `--short` regenerates the bank and checks just the
three new levels with the anchored method. The default also runs the
forward enumeration and all control fills. Set `CXX` to select the
compiler executable.
