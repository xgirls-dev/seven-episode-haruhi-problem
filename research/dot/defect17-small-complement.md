# Exact low-weight complements at cost 137

This is a completion test, not a proof of the 5,902 lower bound. Work
in [Halfar's standard-configuration model][model], not the separate
permutation-corridor deficit model. The
[written 5,901 proof][proof] leaves cost 137 as the first open cost.

## Statement

Fix concrete retained items of the cost-137 positive-item reduction,
including the kernel item, with the entry permutation of each
**owned** class known. Exclude the borrowed block from an item's owned
entries. Let the retained totals be $V,W$, using actual item values,
not tabulated upper bounds. If $W\ge91$, every completion consists
of ordinary one-row attachments and at most one other attachment:

| Cost | Owned classes | Weight | Value | Options at fixed labeled slot |
|---:|---:|---:|---:|---:|
| 1 | 5 | 1 | 0 | 1 |
| 2 | 4 | 8 | -6 | 5 |
| 3 | 9 | 9 | -6 | 25 |
| 6 | 29 | 7 | -1 | 6 |

In particular $V\in\{35,36,41\}$ and any completion at residual
weight at most 6 uses only ordinary one-row attachments. A failing
replay of the test below rules out the fixed retained entries. A
passing replay does **not** establish a valid full configuration.

## Proof of the reduction

There are exactly 720 owned classes. Writing $c$ for cost and $b$
for number of owned blocks, the accounting variables satisfy
$w=6c-b, v=b-5c, c=v+w$. For the full configuration,
$w=102, v=35$. Once we prove that no dear part was omitted, summing the
identities of [CUT16 and ITEM16][proof] over the retained full
components gives the same equations for the retained totals,
without needing to interpret partial components physically.

The residual weight is $102-W\le11$. Every omitted dear part has
weight at least 12, before counting its holes or weight-4 links
(CUT16 with excess $g\ge1$). So all parts of every dear component
have been retained. Every non-dear component is represented by at
most one item, or an empty list, and the kernel necessarily has a
retained item. Thus every omitted component is a *whole hanging
component* with $v\le0$, weight at most 11 and no dear place.
An attachment cost $a\ge2$ alone consumes at least 12 weight. A
component with attachment cost 0 and any heavy seam has at least
7 holes by G5 and at least 6 seam weight. A component with
attachment cost 1 and a heavy seam has at least one hole by G4
and at least 12 additional weight. So every residual hanging
component has only weight-3 seams and has attachment cost 0 or 1.

For cost-0 attachment with at least 3 rows, G5 supplies a ring
with one fewer row and at most $11-7=4$ holes. For cost-1
attachment with at least 2 rows, G4 supplies a ring with the same
row count and at most $11-6-1=4$ holes. The ring bound
TR(0..4) of [Halfar's proof][proof] is at most 5. The small
cases not covered by these ring bounds already have fewer rows.
Therefore the component has at most 6 rows if $a=0$, or 5 if
$a=1$. Neither cutoff is a search heuristic.

To obtain the table, rename the slot to `0123456`. Enumerate the
possible exact first attachment weight $w_1\ge2$, with
$w_0=4+a-w_1\ge2$. Try each weight-$w_1$ successor, each length
1..6 along the weight-2 row orbit, then all weight-3 successors of
each row exit. Stop only on the bounds just proved, or on a
repeated or slot class. At each endpoint require exact return
weight $w_0$ to the rotation of the slot, $6c-b\le11$, and
$b\le5c$. A row's exit and its internal block entries are
computed from the permutation itself. The resulting 37
orientation-specific options yield the table. In an
ordinary attachment, the five owned classes and its slot class
are the same six classes as the ordinary ring, but the **phase
at the parent block** still matters.

The cheapest nonordinary component has weight 7, so two cannot
fit. The omitted total value is therefore 0, -1 or -6. The full
value is 35, which gives the three allowed retained values.
For fixed entries the residual cost is $B=137-V-W$ and
the number of uncovered classes must be
$5B-(V-35)$.

## Phase-aware completion

`verify-defect17-complement.py` generates the catalogue, then
fits concrete components to a class mask. The `check_cost137`
entry point takes physical block entries and the actual retained
values, checking the accounting before attempting completion. Each component must
own previously uncovered classes and attach at an unused slot
on either a retained block or a previously added complement
block. It rejects the slot if the parent's physical block entry
is the rotation of that slot (R2). Trying all rooted growth
orders is exhaustive: the forest of any real completion can be
added in parent-before-child order after promoting all retained
blocks to roots.

Promotion deliberately ignores the validity of the already
retained attachments, including any slots they reserve, and any
connectivity requirements between retained pieces. Passing means
only that this relaxed completion is possible. Failure is
conclusive for the given retained entries within the stated
budget. A class-only ring cover can be possible when the
phase-aware completion is not.

Run `python3 -S verify-defect17-complement.py`. The self-test
replays one positive control per normalized option, a mixed
ordinary/nonordinary control, a slot-phase counterexample,
and an impossible-loss negative. This is a catalogue and
completion rule for concrete high-weight retained candidates,
not an enumeration of those candidates. For $W\le90$ the
budget may allow additional component types, and this catalogue
is not complete.

[model]: https://github.com/jhalfar/superpermutations/blob/be136d24541c5e317b04ebe11cfb0b27111df626/proofs/lean/n7/LowerBounds/NConfig.lean
[proof]: https://github.com/jhalfar/superpermutations/blob/be136d24541c5e317b04ebe11cfb0b27111df626/proofs/n7_5901/PROOF_5901.md
