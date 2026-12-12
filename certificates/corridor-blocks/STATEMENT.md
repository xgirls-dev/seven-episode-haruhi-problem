# A finite low-excess census without a deficit cutoff

**Result.** For a shortest seven-symbol superpermutation with $R=L-5046$,
the [corridor deficit](../../research/dot/README.md#november-28-2026-exact-corridor-accounting)
satisfies

$$
U+5R-4305 \ \ge\ 2(U\bmod 2).
$$

In particular, a shortest 5,901-play word would require $U=30$ or
$U\ge32$. This raises the floor of 25 in the
[5,902 coverage map](../../research/dot/u25-global-5902-coverage.md)
and skips 31. The bound is on the corridor deficit, not the number of
plays. The unrestricted length question remains open.

The second result is a reusable catalogue. It includes every open
O/A/B/$q$ block of excess at most nine, with no upper bound on its
deficit assumed. Even repeated classes are allowed and charged at their
actual multiplicity. This supplies an independent check on the older
chain and marked-component tables.

## Blocks and the finite search

A block consists of $k\ge1$ ordinary strands $O^{i_j}$, $0\le i_j\le5$,
separated by single A, B or $q$ moves. Normalize the first good state
to 1234567, with the omitted symbol last. The four operations on
$abcdefg$ give

| Move | State |
| --- | --- |
| O | bcdefag |
| A | cdefbag |
| B | cdefbga |
| $q$ | bcdefga |

In the sequence of rotation classes, merge the endpoints of each $q$
into one slot. Write $r$ for the number of slots minus the number of
distinct classes. A class used three times costs two repetitions.
Let $d=\sum_j(5-i_j)$ and use $q$ also for the number of $q$ moves. Put

$$
e=5+2d-k+q+6r.
$$

The number of distinct classes is $6k-d-q-r=30+11d-6e+5q+35r$.
The program allows repeated raw states, so the census is a superset
of the blocks needed in simple pieces.

**Why the prefix bound is safe.** Split between two successive strands
and delete the intervening seam. For A and B, the two slot lists
concatenate. For $q$, one slot is merged, and the two class sets
necessarily share at least that class. In all cases $r\ge r_1+r_2$.
Consequently

$$
e\ge e_1+e_2-5+[\text{deleted seam is }q].
$$

Suppose a negative-excess block existed and choose one with the fewest
strands. Its proper suffixes have nonnegative excess. Every nonempty
proper prefix would therefore have excess at most four. The program
would reach this first negative example and fail. It never does. This
argument also holds for a suffix starting at a different state because
relabeling preserves all costs and intersections.

Now every block of excess at most $b$ has **all** strand-boundary
prefixes of excess at most $b+5$. Starting at the normalized state,
the verifier tries every strand length and all three next seams.
It tests the bound only after accounting for the whole strand, or when
even a full strand could not meet it. During a strand, the accumulated
repeat cost can only increase. There is no limit on depth, deficit,
time, or the number of visited nodes. Both searches return normally.

## Census

| Cap | Admitted prefixes | Retained traces | With B or $q$ | With repetition | Maximum deficit |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 5 | 95,932 | 3,046 | 1,544 | 0 | 20 |
| 9 | 11,088,980 | 375,080 | 299,470 | 324 | 30 |

Counts are of normalized spellings before any reversal or mask
deduplication. The marked and repeating columns can overlap.
[The full table](counts.tsv) separates those flags. Its first
consequences hold for arbitrary deficit.

* Every odd-deficit block costs at least two. Every block with a
  B or $q$ costs at least three for even deficit and four for odd.
* The first repetition costs eight, and no block through cost nine
  has more than one repetition.
* At cost at most four the only block closing at an actual A or B
  seam is five full strands separated by A moves, closing at A. It
  has deficit zero and covers 30 classes. This is the rotor.
* At deficit 24 there are 616 repetition-free marked traces of
  excess at most nine. At deficits 25 through 30 the corresponding
  counts are 240, 134, 6, 2, 0, 0. No deficit above 30 occurs at
  this cap.

## Applying the census to a shortest word

Use the simple pieces of the exact corridor decomposition. An isolated
cycle of only extra permutation arcs can be removed while retaining
all mandatory arcs and connectivity, so it is absent in a shortest
word. Keep the $C$ ordinary six-cycles separate. Let $N$ count the
other cycles. In the incidence multigraph on pieces and 720 classes
there is one edge per slot. It is connected, with $1+O+T$ edges and
$720+1+C+N$ vertices. Its cycle rank is $X=S-N$, using the notation of
the [exact identity](../../research/dot/README.md#november-28-2026-exact-corridor-accounting).
Parallel incidences from repetitions within pieces use at most $X$
units in total. Call their total $r_{\rm int}$.

Write $J=\sum_{j=3}^6(j-2)T_j$. For each piece other than the $C$
ordinary rings define its cost by

$$
p=\begin{cases}
5+2d-k+q+5J_{\rm piece}+6r_{\rm piece} & \text{open path},\\
6+2d-k+q+5J_{\rm piece}+6r_{\rm piece} & \text{cycle}.
\end{cases}
$$

Here $k$ counts strands including empty ones. Its sum over these
pieces is $T+q+1$. Substitution in the exact identity gives

$$
U+5R-4305=\sum p+6(X-r_{\rm int}).
$$

On the open path, splitting at every long join of length $j\ge3$
gives the sum of the block costs, plus $5(j-3)$ per join and six
per repetition across blocks. A cycle with a long join may first
be opened there. This reduces its cost by $1+5(j-2)\ge6$ and
preserves its slots. A cycle with no long join but with A or B
may be opened there, reducing cost by one and preserving slots.
A remaining O/$q$ cycle has $k=q$, hence cost at least $6+2d$.

All terms are therefore nonnegative. If total deficit is odd, some
block or O/$q$ cycle has odd deficit and contributes at least two.
This proves the displayed bound. No winding normalization or prior
deficit cutoff is needed in this step.

## Replay

From the repository root with LF checkout, Python 3.10+ and a C++20
compiler supporting the existing GNU headers, run

```sh
python -B certificates/corridor-blocks/verify.py
```

The replay pins sources and both complete output digests. An independent
Python walk reconstructs the 3,046 traces using appended letters and
lexicographic rotation classes. The C++ replay checks the larger table
and every literal closure. Removing special marks and repetitions
through deficit 24 gives 74,905 plain traces. Applying the earlier
odd-deficit filter gives exactly the same 43,779 strings as the
independent direct/split generator.

For a reusable bank, compile `research/dot/corridor-blocks.cpp` with
`-O3 -std=c++20` and run `blocks 9 blocks.tsv`. Columns are deficit,
excess, number of $q$ seams, repetitions, closure (0 none, 1 A, 2 B),
and spelling. Digits in the spelling give ordinary strand lengths.
