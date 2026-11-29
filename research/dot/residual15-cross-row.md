# Strict improvements across the retained/suffix boundary

The [ending-only search](residual15-optimal-tail.md) could not save
a play. Letting the ending trade places with blocks in the preceding
row does: twelve normalized local geometries have a verified saving
of at least one play. Those geometries cannot occur in a globally
shortest playlist.

## Scope

Take any of the six normalized dear suffixes. Let the preceding
retained segment be the last `k` blocks of the retained kernel,
where `1 ≤ k ≤ 6`, with exact weight-2 joins between them. The
suffix comes next by an exact weight-5 seam. Keep one more retained
block fixed as the anchor; its join into the `k` blocks has
exact weight 2, 3 or 4. Every class in the anchor, retained
segment and suffix must be distinct.

The checker enumerates the terminal retained block against the
normalized suffix, walks back along the unique distinct-class
weight-2 predecessor to collect `k` blocks, and tries every legal
anchor. It uses the previous exact free-end tour search to optimize
the order of the `k` retained blocks and the entire suffix, keeping
all entry phases fixed. The retained blocks need not stay together
or ahead of the suffix. Separately, it tests arbitrary phase changes
with the original order held fixed; even ignoring attachment slots,
that second test has no strict improvement.

| Retained blocks included | Anchor weight 2 | Anchor weight 3 | Anchor weight 4 |
|---:|---:|---:|---:|
| 1 | 0 / 563 | 0 / 2,735 | 0 / 12,441 |
| 2 | 0 / 483 | 0 / 2,583 | 0 / 11,999 |
| 3 | 0 / 447 | 0 / 2,132 | 0 / 9,320 |
| 4 | 0 / 417 | 0 / 2,006 | 8 / 8,552 |
| 5 | 0 / 399 | 0 / 1,542 | 3 / 8,573 |
| 6 | 0 / 0 | 0 / 1,197 | 1 / 7,580 |

All twelve positive cases begin with a weight-4 anchor. For example,
with suffix exit `6201354`, anchor entry `3642015`, and last
retained entry `3452016`, include the final four retained blocks
to get a saving of one play. The replay spells both the original
and replacement strings and verifies the same seven rotations of
every fixed entry. Every attachment keeps its exact slot and parent
because no block entry changes. The prefix up to the fixed anchor
is untouched. Thus this is a strict shortening if the indicated
local geometry is present, not an equal-cost tie-break.

The search counts local geometries, not complete retained kernels.
The twelve exclusions do not by themselves rule out the whole
dear-suffix branch or change either global bound.

```sh
g++ -O3 -std=c++17 verify-residual15-cross-row.cc -o cross-row
./cross-row          # optional inclusive range of k, e.g. ./cross-row 4 6
```
