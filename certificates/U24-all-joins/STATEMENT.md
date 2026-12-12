# All zero-rotor join counts at deficit 24

**The class-disjoint unmarked path with loss nine cannot complete at
5,904 plays.** This covers the entire interval $0\le D\le16$ in one
search. The 13- and 14-join cases give 115 and four distinct canonical
masks respectively. None has ordinary-ring support. The last two
depths have no complete path.

## Scope

Use the [zero-rotor reduction](../../research/dot/README.md#deficit-24-initial-slices-of-the-zero-rotor-branch)
at $R=858$, $U=24$, $q=B=K=P=X=W=0$. The $D+1$ A-chains are joined by
irreducible corridors of length three. For a chain of $k$ strands, put
$d=\sum(5-i)$ over its ordinary lengths $i$, and $\ell=5+2d-k$.
The path has total $d=24$, total $\ell=9$, and

$$
\sum (30+11d-6\ell)=240+30D
$$

distinct classes. Its required $96-6D$ ordinary rings must complete
an incidence tree. The bank has 43,779 normalized spellings. Its
odd-deficit filter is safe because the remaining odd deficit requires
at least two loss units. The [block census](../corridor-blocks/STATEMENT.md)
also reconstructs the same bank using a different recursion.

## The starting point is determined by the path

Assign a chain the auxiliary score $5d-6\ell-2$. This score only
determines enumeration order. Its total is $66-2(D+1)\ge32$.
Form cumulative sums starting at zero, and take the **last occurrence
of the minimum**. There is a chain immediately after this cut since
the final sum is positive.

Start there, renaming the seven letters to put its first state in
identity phase. Grow to the right until the actual path end. Every
nonempty prefix on this side has strictly positive score. Then grow
backwards from the saved starting state using inverse moves. Each
prefix of this leftward extension has score at most zero. Conversely
these two conditions make the chosen cut precisely the last minimum.
Ties on the left are allowed. This visits each directed spelling once
up to relabeling.

When considering a turn with remaining totals $a,b$ and at most $n$
chains left, the score of the prospective entire left side is at least
$5a-6b-2n$. If that is positive the turn is impossible. No lower
bound on a *partial* left score is used. A separate table of minimum
chain counts ignores all geometry and rules out budgets that cannot
fit even in that relaxation.

A prefix tree shares common O/A move sequences. Every T3 choice is
tried at the literal state, and every new chain must avoid all classes
already used. Before deduplication the code relabels the final path
by its left endpoint. Reversing the first six symbols at each state
and reversing traversal preserves the available moves, classes and
ordinary rings. Thus it suffices to retain first deficit at most last
deficit. Both orientations are retained on ties.

## Census and completion

| Joins | Directed paths | Canonical paths | Distinct canonical masks | Pass ring union |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 474 | 474 | 474 | 98 |
| 1 | 9,866 | 5,338 | 5,328 | 307 |
| 2 | 85,985 | 45,716 | 42,695 | 814 |
| 3 | 404,724 | 217,318 | 176,406 | 724 |
| 4 | 1,252,023 | 685,809 | 437,692 | 278 |
| 5 | 2,743,498 | 1,526,737 | 734,003 | 91 |
| 6 | 4,335,554 | 2,464,381 | 851,381 | 20 |
| 7 | 5,108,322 | 2,964,043 | 708,917 | 35 |
| 8 | 4,444,540 | 2,643,934 | 433,819 | 0 |
| 9 | 2,903,010 | 1,783,105 | 197,159 | 0 |
| 10 | 1,250,282 | 783,001 | 59,175 | 0 |
| 11 | 538,296 | 341,328 | 15,204 | 0 |
| 12 | 65,520 | 45,184 | 1,579 | 0 |
| 13 | 6,304 | 3,680 | 115 | 0 |
| 14 | 256 | 128 | 4 | 0 |
| 15 | 0 | 0 | 0 | 0 |
| 16 | 0 | 0 | 0 | 0 |
| **Total** | **23,148,654** | **13,510,176** | **3,663,951** | **2,367** |

An eligible ring touches the fixed path in at most one class. Allowing
the union of all such rings is a necessary test. The supported masks
all have $D\le7$. The separate union checker agrees on them, and the
[uncapped exact fill](../../research/dot/verify-u22-fill.cpp) rejects
all 2,367 in 244,839 nodes total, with maximum 145,572 for any mask.
For the exact test, root the incidence tree at the path. Each selected
ring has one parent class and five children. The children must cover
the outside classes exactly once. A ring joining two classes already
connected would create a cycle. The search enforces these conditions
for all possible parent choices. See the
[fill argument](../lemmas/six-cycle-fill.md).

## Replay and controls

Run from the repository root with LF checkout, Python 3.10+, Node.js
and a C++20 compiler supporting GNU headers.

```sh
python -B certificates/U24-all-joins/verify.py --workers 3
```

The verifier regenerates the bank, checks [every count](counts.txt)
including visit totals, hashes the supported masks, regenerates the
cycle catalogue and runs both completion checks. The number of
workers is configurable. `--control` restricts the test to $D\le4$.
That run reproduces all 2,221 masks of the
[earlier four-join result](../../research/dot/README.md#deficit-24-four-zero-rotor-joins-excluded).
A separate maximum-weight starting-chain scan agreed through $D=6$.
Two slower long runs of that exploratory algorithm were stopped after
the cumulative-score method replaced it. Their partial outputs and
a timing sample contribute no exclusions. The full cumulative-score
run completed without a time or node cap.

This closes the stated family only. Marked components, additional
incidence rank, other cycles and other deficits require separate
arguments.
