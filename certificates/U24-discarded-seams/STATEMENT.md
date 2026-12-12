# Deficit 24 when cuts remove every special seam

A winding-free shortest candidate at $R=858$ and $U=24$ cannot have
$q+B>0$ with no surviving special component. This is the case *between*
the marked-component searches and the unmarked ($q=B=0$) search.
The unrestricted minimum length remains open.

## Accounting for each cut

Use the [repeat-cut argument](../../research/dot/README.md#deficit-nineteen-excluded-by-charging-cuts-to-repeats)
and the [deficit-24 bounds](../../research/dot/README.md#deficit-24-three-special-components-excluded).
Split at all long seams. Open each remaining mixed cycle at an A when
possible, otherwise at a B when possible. Then cut the incoming special
seam of an A-chain when it introduces a nontrivial class repeat in the
current segment. Let $J$ count the initial A/B cuts, $c$ the repeat cuts,
and $c_q$ the repeat cuts at a $q$.

With no special component surviving, the nine units above base 48 pay for

$$
K+P+X+5(P-J)+5(X-c)+c_q+W+M+E_A+2u_{Oq}.
$$

Here $P$ counts mixed cycles, $X$ is the excess incidence rank, $K$ counts
A-only cycles, $W$ is the long-transition penalty and $M$ is the sum of
the remaining open A-chain losses. $E_A$ is the A-only cycle excess over
twice their deficit. Pure O/$q$ mixed cycles of total deficit $u_{Oq}$
receive no opening credit. Every term is nonnegative. An O/$q$ cycle
costs $6+2u$ and has $u\le1$ here. Deficit zero is a removed winding.
At deficit one, avoiding adjacent full strands leaves only $O^4q$ and
$O^4qO^5q$ up to rotation. Neither closes.

If no repeat cut occurs, a $q$ or B can only have disappeared at an
initial B cut. But a single B changes the omitted letter and O and A
preserve it. That cycle cannot close. Thus $c\ge1$.

## Pair census

On the stated branch each repeat cut separates two A-chains. Normalize
the **last state of the left chain** to 1234567. Spell that chain
backwards and the right one forwards at the actual $q$ or B target.
For $q$ remove just the automatic common endpoint class. The following
are the minimum remaining overlaps and counts of overlap exactly one.
The dashes are beyond the available budget.

| Combined loss | B minimum | B singleton pairs | $q$ minimum | $q$ singleton pairs |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 27 | 0 | 27 | 0 |
| 1 | 22 | 0 | 21 | 0 |
| 2 | 11 | 0 | 10 | 0 |
| 3 | 9 | 0 | 8 | 0 |
| 4 | 4 | 0 | 3 | 0 |
| 5 | 3 | 0 | 2 | 0 |
| 6 | 2 | 0 | 1 | 16 |
| 7 | 1 | 4 | 0 | 88 |
| 8 | 0 | 39 | — | — |

The bank contains all chains required here. It omits odd-deficit
loss-eight chains, which would require another odd deficit at cost at
least two. The alternative of putting that odd deficit in an O/$q$
cycle was already excluded. A-only cycles have even deficit.

* If $X>c$, then $X\ge2$ and the unused credit costs five more.
  Thus $M\le2$ and $X\le4$. Even the smallest overlap in the first
  three rows exceeds the entire rank budget. Distinct repeated slots
  on a piece each use a unit of rank.
* If $X=c$, every cut accounts for exactly one nontrivial overlap.
  Each cut and its two chains cost at least eight. Three or more cuts
  leave at most six loss units for B, or five if a $q$ occurs. With two
  cuts a $q$ would leave at most six loss units, too few for any B,
  and two $q$ cuts leave only five. Two B cuts would have to share
  a middle chain carrying all seven loss units. None of the four B
  singleton pairs at loss seven has a zero-loss side.

Thus $X=c=1$, leaving at most one unit outside the cut pair. A missed
initial cut, a long penalty and a nonrotor are all too expensive. An
accounted mixed cycle would have to contain this pair and close at a
literal A or B. No affordable pair does. The remaining exterior chains
all have even deficit since each odd one costs at least two. There are
71 distinct normalized even-deficit pairs, eight with one unit left
and 63 with none.

## Exterior and ordinary rings

Grow both wings through all eight T3 targets at each literal phase.
The verifier uses both orientations and counts traces before merging
equal masks. It includes the empty wing. The consumed repeat leaves
no room for another intersection.

| Rotors | Arithmetic wing matches | Disjoint matches | Distinct masks |
| ---: | ---: | ---: | ---: |
| 0 | 17,819,678 | 8 | 2 |
| 1 | 214,584 | 0 | 0 |

Each mask has 515 classes. As the fixed path already uses the sole
unit of incidence rank, any ordinary ring can meet it at most once.
The union of the path and **all** such rings misses 17 classes in
each case. This rules out completion without a search cutoff or an
assumption that the eligible rings can be used simultaneously.

## Replay

From the repository root, with Python 3.10+ and a C++20 compiler, run

```sh
python -B certificates/U24-discarded-seams/verify.py
```

The verifier checks the source digests, regenerates the chain bank
using the direct and split generators, and checks every table and both
final masks. Set `CXX` to the compiler executable if needed. The
accounting and the reduction to these finite cases are mathematical
arguments outside the program.
