# Cost 137: completion with residual weight up to 13

This extends the [phase-aware completion rule](defect17-small-complement.md)
from retained weight 91 down to 89. It applies to actual retained items,
not table-cap values. It tests only whether their remaining physical
classes can be covered, not whether the retained pieces themselves fit.
The [preceding screen](defect17-complement-screen.md) and this replay put
1,027,301 of 1,113,067 remaining arithmetic profiles in range; none of
those numbers counts concrete candidate playlists.

Write retained weight and value as W and V, residual weight R = 102 - W.
The total weight and value of a cost-137 configuration are 102 and 35
because it owns exactly 720 classes in [Halfar's model][proof].

## The omitted partial-piece branch is impossible

At W = 89 or 90, a single omitted dear part could fit by weight. There
cannot be two: each costs at least 12 weight. In the CUT16 formulas, a
dear part with seam excess g, q internal heavy links, and h holes costs
h + 6(q + 1 + g) weight, plus 7 if it borrows. Thus, within R <= 13 it
must be nonborrowing with g = 1, q = 0 and h <= 1. Its underlying chain
has at most 5 rows by D(0,0..1) and the part has value m - h - 10 <= -5.
All other omissions have nonpositive value, so V would have to be at
least 40.

The exact RX profile census with inherited joint subset caps instead
gives V <= 39 for every profile at W = 89 and 90. The new check reproduces
the earlier per-excess counts and reports the cumulative number permitting
each V threshold. In total there are 19,502 surviving profiles at W = 89,
and 23,509 at W = 90. Neither count includes a profile permitting 40.
Therefore all dear parts were retained. The residual again consists
only of whole non-dear, nonpositive hanging components.

## Whole-component catalogue

Attachment cost a is 0 or 1, and all seams are weight 3 or 4. For a = 0,
if there is any weight-4 seam, G5 gives at least 7 holes; for a = 1 and
any weight-4 seam, G4 gives at least 1 hole. Combined with weight
h + 6(a + j) for j weight-4 seams, this permits at most one such seam.
If there is one, equality at weight 13 is forced. The G4/G5 cyclic
geometry then has zero holes, and cutting it at the sole weight-4 seam
gives a chain with at most 5 rows. The original component thus has at
most 6 - a rows. If all seams are weight 3, G4/G5 yield at most 6 holes
in the ring. The published ring caps through 6 holes are at most 10,
giving at most 11 - a rows. The small cases not giving a ring already
fit these bounds.

Normalize the slot to 0123456 and enumerate exact first/return
attachment weights, successive row lengths along the weight-2 orbit,
and exact weight-3/4 seams. Keep distinct physical classes, avoiding
the slot class. Terminate at the proved limits above; keep weight <= 13
and value <= 0. The replay enumerates:

| Weight | Cost | Owned classes | Value | Normalized options |
|---:|---:|---:|---:|---:|
| 1 | 1 | 5 | 0 | 1 |
| 7 | 6 | 29 | -1 | 6 |
| 8 | 2 | 4 | -6 | 5 |
| 9 | 3 | 9 | -6 | 25 |
| 13 | 6 | 23 | -7 | 22 |
| 13 | 7 | 29 | -6 | 80 |
| 13 | 11 | 53 | -2 | 81 |

No two nonordinary components fit. At W = 89 or 90, every component
of value <= -6 is excluded by V <= 39; W >= 91 already
[excludes them](defect17-complement-screen.md). Hence there are only
ordinary five-class attachments, at most one 29-class attachment of
weight 7, or a single 53-class attachment at W = 89. The last option
uses the whole residual budget and requires V = 37. These restrictions
do not assert that any retained entries admit a completion.

## Replay

Use the same [pinned D][d] and [RX][rx] tables as before:

```sh
node screen-residual13.js capD.txt capD_r.txt
g++ -O3 -std=c++17 verify-residual13.cc -o replay
./replay
python3 -S complete-residual13.py ./replay
```

The Python test checks a synthetic positive per remaining component
type and a negative due solely to slot phase. The phase-aware checker
permits every retained block to serve as a root and ignores slot
reservations of retained attachments. Every true completion lies in
this relaxation; an accepted output is not a full witness. The
enumeration does not enumerate the retained geometry. This is a
completion reduction, not an improved lower bound.

[proof]: https://github.com/jhalfar/superpermutations/blob/be136d24541c5e317b04ebe11cfb0b27111df626/proofs/n7_5901/PROOF_5901.md
[d]: https://raw.githubusercontent.com/jhalfar/superpermutations/be136d24541c5e317b04ebe11cfb0b27111df626/proofs/n7_5901/table/capD.txt
[rx]: https://raw.githubusercontent.com/jhalfar/superpermutations/be136d24541c5e317b04ebe11cfb0b27111df626/proofs/n7_5901/table/capD_r.txt
