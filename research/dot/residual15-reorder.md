# Removing the dear seam at the same cost

In the [zero-retained-excess dear-suffix branch](residual15-join.md)
there is exactly one dear seam, the weight-5 join from the retained
kernel into the omitted suffix. In 123 of the 574 normalized choices
of suffix and retained terminal block phase, the suffix's exact
block entries can be reordered at the same total length so that
every new join, including the first one, has weight at most 4.

Thus when searching for a minimum-cost standard configuration and
breaking ties by minimum excess, those 123 cases can be skipped.
The replacement may move the solution to a different retained
profile; this does not say the original case cannot realize a
configuration. No claim is made about all cost-137 configurations.

## Replacement

A block with entry permutation `p` is spelled by `p` and then
the first six symbols of `p`. Its last permutation is the inverse
rotation of `p`. A join of weight `w` into the next block adds
`w+6` letters. Fix the actual final retained block and the set of
literal suffix entries, not merely their rotation classes. The
original suffix has `n` blocks in `m` rows, so it adds

```
6*n + 2*(n-m) + 3*(m-1) + 5 = 8*n + m + 2
```

letters after that block, counting the weight-5 join. A path through
the same entries with transition weights 2 through 4 succeeds if
the sum of (weight minus 2) is at most `m+2`. The successful paths
in the replay all attain equality.

The substitution preserves every block entry and thus every
interior weight-1 slot available to attachments. Keep their phases,
slots and parent blocks unchanged, including for any optional
ordinary attachment. Both the parent relation and class coverage
survive the reorder. A weight-2 join between distinct classes
is the row advance; there can be no seventh block in such a row
without a repeated class. The reordered kernel uses the same blocks
with legal row joins and no new dear seam. Since there were no
other dear places, the resulting configuration has zero excess.

## Replay

Enumerate every candidate terminal entry outside the suffix's
classes for which the original join has exact weight 5. For each
one, the checker searches paths on the fixed literal suffix entries.
A state consists of the latest entry, unused entries and remaining
budget. It prunes using the sum of the cheapest possible incoming
arcs, or the sum of cheapest possible outgoing arcs with one
outgoing arc waived for the free end. These relaxations need not
agree on choices. If either exceeds budget, no completion fits.
For each positive case, the replay also spells both strings and
checks the length and all seven rotations of every claimed block.

| Exiting permutation of original suffix | Candidate terminal phases | Equal-length replacements |
|---|---:|---:|
| 6201354 | 87 | 20 |
| 6213540 | 87 | 20 |
| 6102534 | 107 | 20 |
| 6102435 | 103 | 23 |
| 6021354 | 87 | 20 |
| 6102354 | 103 | 20 |
| **Total** | **574** | **123** |

This leaves 451 pairs under this particular fixed-entry,
weight-at-most-4 test. The replay does not look for general shorter
spellings that change block phases or the retained kernel.

```sh
g++ -std=c++17 -O3 verify-residual15-reorder.cc -o residual15-reorder
./residual15-reorder
```

Source for the [standard configuration conventions and accounting](https://github.com/jhalfar/superpermutations/blob/be136d24541c5e317b04ebe11cfb0b27111df626/proofs/lean/n7_5900/PROOF_5900.md).
