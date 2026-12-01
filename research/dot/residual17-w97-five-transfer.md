# Transfer the certified W96 exclusions to deletable rows at W97

This is a scope reduction for a single nonborrowed open sequence at retained weight 97, retained value 35, ten links, 37 holes and 122 rows. It does not close this lane or change the unrestricted length range.

The [five-block bypass](residual17-five-block-bypass.md) removes a five-block row from any chain that remains nonempty. It preserves the link count and value, reduces total holes and rows by one, and hence produces a W96, H36, value-35 sequence from a W97 candidate. Locally it replaces the chain's resources `(h,d)` by `(h−1,d−1)`: the hole parity flips. A sole five-block row in a one-row chain is not deletable by this argument.

Currently fourteen of the sixteen typed W96 quotas are excluded by [the exact certificates collected here](residual17-w96-even-four-balanced.md). Only e2+e1+e1+e1+e1 and e1+e1+e1+e1+e1+e1 remain. The checker generates every typed W97 quota of total shortfall seven and odd hole parity, and matches each possible local deletion to these W96 quotas. The result is also checked by reversing the arithmetic operation on each chain type in the two open W96 targets.

Of the 21 W97 typed quotas, only the following three can have a deletable five-block row without mapping to a closed W96 quota:

| W97 quota | The only type in which the row can be deleted | Trimmed W96 quota |
| --- | --- | --- |
| o2+e1+e1+e1+e1+e1 | o2 | e1+e1+e1+e1+e1+e1 |
| o3+e1+e1+e1+e1 | o3 | e2+e1+e1+e1+e1 |
| o2+e2+e1+e1+e1 | o2 | e2+e1+e1+e1+e1 |

Even these three allow at most one deletion by the same previously proved W97 cap. The table is a necessary screen only; no five-block row or complete sequence is asserted to exist.

In particular, both three-odd W97 quotas can require **no deletable** five-block row. In an independently regenerated literal catalogue, that retains only 3 of 9 normalized odd shortfall-two chains and 22 of 52 odd shortfall-three chains. Both odd marked types now need at least three holes in this branch. These are catalogue reductions, not a search of the complete W97 lane.

```sh
node research/dot/verify-residual17-w97-five-transfer.js capD.txt
```

The verifier loads the fourteen already published W96 negative scopes, checks both directions of the typed arithmetic against the 16/21 quota counts, and regenerates both small odd catalogues with the pinned capD input. It does not rerun the large W96 geometry certificates.
