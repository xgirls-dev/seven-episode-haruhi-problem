# Literal attachment for the two-symbol giant ring

The earlier [two-symbol audits](residual15-five-spare.md) let the large ring borrow an arbitrary phase from one of the kernel's 82 classes. The standard configuration has a more specific requirement. This applies to the cost-137, W88/V38 branch with one hanging component, and the argument itself does not restrict the number of final symbols.

## Inverting the borrowing operation

Use the definitions of [the standard configuration and slot rule](https://github.com/jhalfar/superpermutations/blob/be136d24541c5e317b04ebe11cfb0b27111df626/proofs/lean/n7/LowerBounds/NConfig.lean#L63-L132). Write `sig` for rotation by one and `J(u,v)` for the overlap weight from entry `u`'s block exit to entry `v`. For entries in distinct circular classes, `J(u,v)=2` exactly when `v=tau(u)`: a two-letter shift has just two choices for the appended letters, and the other choice remains in the same circular class.

Let the slot vertex be `v` and put `b=sig(v)`. The two attachment weights are exactly `J(last,b)` and `J(b,first)`, with `last` and `first` the last and first entries of the hanging component. The component occupies classes disjoint from the kernel, so both comparisons are cross-class.

- Cost zero (H0b): both weights are 2. Inserting `b` makes the old last row, `b`, and the old first row a single weight-2 row. The borrowed block is strictly inside that row.
- Cost one (H1 with light internal seams): one weight is 2 and the other is 3. Inserting `b` extends one old end row and uses a weight-3 seam at the opposite end of the inserted block. The borrowed block is at one end of a row of length at least two.

Thus the inserted phase is exactly `sig(v)`, and it is **not a singleton row** in either case. The slot rule requires `sig(v)` not to be a literal block entry of the original configuration. The one original entry of the borrowed class lies in the kernel, so this excludes precisely its kernel phase; it does not prohibit borrowing a different phase of the same class.

Conversely, a valid single ring with a borrowed phase different from the kernel's phase and in a non-singleton row admits the local inverse. Delete the borrowed block. At an interior position split the row around it and place the suffix first and prefix last; both attachment weights are 2. At an end shorten the row and turn its other incident seam into the weight-3 attachment; the remaining attachment has weight 2. In both cases the slot is the exit of the deleted block and is not the kernel block's exit. This does not assert the existence of a ring satisfying these local conditions.

## Exact replay of the loose layers

Each of the 11 masks has two normalized literal kernels. Test the exact entry for each kernel separately, and test whether the borrowed block occurs in any surviving concrete row of length at least two. A triple is excluded only if both kernel geometries fail.

| Final group lower bound | Prior loose triples | Excluded by attachment | Still open after this test |
|---|---:|---:|---:|
| 107 | 30 | 0 | 30 |
| 108 | 726 | 451 | 275 |
| 109 | 1,344 | 723 | 621 |
| 110 | 118 | 116 | 2 |
| 111 | 22 | 19 | 3 |
| Total | 2,240 | 1,309 | 931 |

Of the exclusions, 1,287 have no eligible non-singleton borrowed row. Another 22 fail the literal phase test despite having such a row. In particular, mask 0, symbols 2/6, borrow `4012356` fails: both literal kernels already enter that class at `4012356`. Its previously recorded 148-row relaxed selection therefore cannot attach, independent of the row count or seam matching.

The script checks the cross-class weight-2 identity and the inverse overlap identities for all 5,040 phases, and retains the separate kernel geometries. This is a local attachment exclusion, not an optimality proof.

```sh
HARUHI_SLOT_SCREEN=1 node research/dot/verify-residual15-one-spare.js
```

Use the optional zero-based mask argument to shard the replay. Existing audit and row-export modes remain available.

## Six-spare audit

The [direct guard budget](residual15-guard-budget.md) checked all 301 triples at final group lower bound 114. The 20-second-per-case batch excluded 279 and timed out on 22. The literal attachment test does not exclude those 22. Their exact keys (zero-based mask, two final symbols, borrowed entry) are saved in [the open-case list](residual15-six-spare-open.json), so they are not lost or counted as exclusions.

```sh
HARUHI_DUMP_BOUND=114 node research/dot/verify-residual15-one-spare.js \
  | python3 research/dot/verify-residual15-guard-budget.py - 20
```

Together with the literal attachment audit of the disjoint loose layers, these results leave 953 previously surviving two-symbol triples unexcluded: 22 at bound 114 and 931 at bounds 107 through 111. No length bound changes.
