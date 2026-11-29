# Cost 137: residual weights 14 and 15

This extends the concrete [weight-13 filter](residual13.md) to retained
weights 88 and 87 in [Halfar's standard-configuration model][proof].
It does not rule out all cost-137 configurations. Here `V,W` are
actual retained value and weight; the missing weight is `102-W`,
the missing cost is `137-V-W`, and the total value is 35.

## Two kinds of completion

Running the existing exact-RX and inherited joint-cap census at
weights 87 and 88 gives 13,752 and 16,348 arithmetic profiles,
respectively. No one of these permits retained value 40. Thus every
omitted item or itemless whole component must have loss at most four:
the losses are nonnegative, and their sum equals `V-35`.

**An omitted dear part.** By CUT16, its base weight is at least 12.
Two such parts cannot fit. In a residual of weight at most 15 it has
excess (g=1), zero internal weight-4 links, no borrowed class, and
at most three holes. With (m) rows and (h) holes its cost is
(m+2), weight (h+12), and loss (h+10-m). Table D bounds (m)
by 5, 5, 9, 9 at holes 0, 1, 2, 3. Losing at most four leaves:

| Holes | Rows | Weight | Loss | Normalized ordered entry lists |
|---:|---:|---:|---:|---:|
| 2 | 8 | 14 | 4 | 2 |
| 2 | 9 | 14 | 3 | 1 |
| 3 | 9 | 15 | 4 | 3 |

The replay fixes the first row's entry to 0123456, tries all lengths
1 through 6 along the weight-2 orbit and all exact weight-3 seams
between rows, and rejects repeated physical classes. It is exhaustive
under the bounds above. These are internal chains, not claims that a
chain can join a particular retained component. For residual 15, a
weight-14 chain must be accompanied by one ordinary weight-1
attachment. An omitted dear part requires at least one remaining
excess unit.

**No omitted dear part.** Every omission is a whole non-dear hanging
component. As in the weight-13 case, attachment cost (a) is zero
or one, and there can be at most one weight-4 seam (geometry G4/G5
and weight (h+6(a+j)) with (j) such seams). With all light seams,
G4/G5 yields a ring of at most eight holes, with (m) rows if (a=1)
or (m-1) if (a=0). RX through eight holes is at most 16 rows,
so (mle17-a); smaller cases not giving a ring already satisfy
this inequality. With one weight-4 seam the cyclic geometry has at
most two holes, and cutting at that seam gives a chain of at most
nine rows by D. Thus (mle10-a).

The normalized attachment enumerator now finds exactly these options
under the loss bound:

| Weight | Cost | Owned classes | Loss | Normalized options |
|---:|---:|---:|---:|---:|
| 1 | 1 | 5 | 0 | 1 |
| 7 | 6 | 29 | 1 | 6 |
| 13 | 11 | 53 | 2 | 81 |
| 15 | 13 | 63 | 2 | 16 |

The only nonordinary multisets that fit are a single weight-7, two
weight-7, a single weight-13, or (at residual 15 only) a single
weight-15 component, with ordinary attachments filling unused weight.
The branch with no omitted dear part has loss at most two. The dear
branch permits only an additional ordinary attachment, since its
remaining weight is at most one.

## Concrete filter

Given actual retained block entries (not counting borrowed copies),
index each catalogued relabeling by its exact missing class mask. In
the whole-component branch, pick an uncovered class with the fewest
currently feasible options and try all such components, with disjoint
owned masks and no reused physical slot. At a full cover, repeatedly
attach every available component at a phase-eligible known parent.
With distinct slots and owners this reachability test is monotone.
Keep the phase restriction (r_1(mathrm{slot})
emathrm{parentEntry}).
Already retained blocks are promoted to independent roots, and their
reserved slots are not enforced.

In the dear branch, match the missing mask against all relabelings of
the six normalized internal chains, then permit their entries to act as
additional roots for the optional ordinary attachment. The dear chain's
boundary links are deliberately not enforced. Hence a failure rejects
the fixed retained entries; a pass is only a relaxed completion, not a
geometric witness. Neither this proof nor the checker enumerates the
retained geometries.

```sh
node screen-residual15.js capD.txt capD_r.txt
g++ -std=c++17 -O3 verify-residual15.cc -o residual15
./residual15
./residual15 --dear
python3 -S complete-residual15.py ./residual15
```

The pinned table downloads and hashes are the same as for the
[weight-13 replay](residual13.md). The completion code reuses the
permutation definitions in `verify-defect17-complement.py`.

[proof]: https://github.com/jhalfar/superpermutations/blob/be136d24541c5e317b04ebe11cfb0b27111df626/proofs/n7_5901/PROOF_5901.md
