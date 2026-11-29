# Boundary obstruction for the six omitted dear chains

In the [cost-137 residual-15 reduction](residual15.md), all six omitted
dear chains fail as standalone hanging components. With zero retained
excess, any such omitted chain is therefore a terminal kernel suffix.
This restricts actual cost-137 candidates at retained weight 87 or 88;
it does not settle the kernel-suffix branch or the global bound.

## A two-letter obstruction

Write U for the chain's first block entry and T for its last block
exit (the inverse one-step rotation of its last block entry). A
hanging component with slot S has incoming weight a1 from S to U and
outgoing weight a0 from T to rot(S). Its attachment cost is a1+a0-4,
and both weights are at least two. These are the standard
configuration's attachment conventions.

If this omitted nonborrowing g=1 chain were a standalone hanging
component, the dear place would be its cost-2 attachment, so
a1+a0=6. Number positions in S from 0 to 6. The incoming overlap
fixes positions a1 through 6 of S to the prefix of U. The outgoing
overlap fixes positions 1 through 7-a0 of S to the suffix of T.
The shared positions are exactly a1 and a1+1, so the first two
letters of U must equal the last two of T. This argument uses only
the two overlaps, not class-disjointness and not the phase of the
parent block. Renaming symbols preserves the condition.

In the normalized catalogue, U always begins 01 and the six
exit suffixes are 54, 40, 34, 35, 54, 54. None is 01.
There is no cost-2 slot, even before testing class collisions or
parent phase. The replay independently tries all 5,040 slots for
each chain to confirm the obstruction.

## Zero retained excess pins the join

An omitted dear chain here accounts for one excess unit and there
are no other omitted dear parts. Thus zero *retained* excess means
there is only one dear place in the full configuration.

- If that dear place were in an H1 component with a dear attachment,
  the attachment would be its only dear place and the chain would be
  the whole component. The two-letter obstruction excludes it.
- For an H1 with attachment cost 1 or an H0a, the cyclic construction
  in CUT16 with a single dear seam produces one part, and that part
  necessarily borrows. The omitted chain does not borrow.
- In the kernel, CUT16 gives the retained initial part K and the
  omitted terminal part. They meet at an exact weight-5 seam,
  since the sole dear place has excess one.

The earlier residual check allowed any relabeling that fit the
missing classes. When the actual retained kernel terminal block is
known, require its block exit to reach the omitted first entry by
that exact seam. The checker keeps the earlier optional ordinary
attachment test and returns the same kind of relaxed answer: a pass
does not validate the retained geometry.

For the branch with positive retained excess, a chain may still
be part of a longer hanging component or an internal kernel part.
The standalone obstruction remains true there, but the kernel-suffix
checker is specifically for zero retained excess.

## Replay

```sh
g++ -std=c++17 -O3 verify-residual15.cc -o residual15
python3 -S verify-residual15-join.py ./residual15
```

In addition to all-slot exhaustion, it sets up a mask for each
template that the old completion checker accepts. A compatible
retained terminal entry passes the new test; designating an
incompatible retained terminal entry in the same entry set fails
it. These are synthetic controls, not realizations or exclusions of
enumerated retained kernels. The weight-5 predecessor-phase counts
outside each chain's mask are 87, 87, 107, 103, 87, and 103.

Sources: [standard configuration, geometry and attachment accounting](https://github.com/jhalfar/superpermutations/blob/be136d24541c5e317b04ebe11cfb0b27111df626/proofs/lean/n7_5900/PROOF_5900.md)
and [CUT16](https://github.com/jhalfar/superpermutations/blob/be136d24541c5e317b04ebe11cfb0b27111df626/proofs/n7_5901/PROOF_5901.md).
