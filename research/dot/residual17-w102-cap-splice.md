# Six additional weight-102 eleven-link quotas checked with tighter caps

Scope: a sequence with eleven weight-four links, 36 holes and 126 rows, yielding weight 102 and value 35. Including the [first three quotas](residual17-w102-slack.md), nine of the sixteen are excluded. The [parity continuation](residual17-w102-parity.md) rules out two more. This does not change the unrestricted lower bound.

## Apply the caps before literal joins

At every extension, each already-built consecutive interval is itself a sequence. For its `q` chains, add the actual holes and rows and use the [verified row cap](defect17-sequence-cap-overlay.md) at `q-1` links. Only intervals ending at the new chain need to be checked. This condition is valid for any physical prefix without assuming it can be completed.

The whole-target checks also bound the hypothetical remainder after removing a first or last shape, and the still-unbuilt suffix at its exact remaining resources. In the o2+o3+e1 quota the suffix test is applied inside the resource dynamic program: for `k` remaining chains, `h` remaining holes and total remaining shortfall `d`, the suffix must fit `5k+2h-d` rows. As the arithmetic program recurses through any proposed suffix ordering, it checks the caps of its further suffixes too. These tests are necessary for a full target, but cannot be used to assert unconditional prefix emptiness.

| Quota | Normalized chains | Prefix checks per replay | Depth-eleven prefixes | Filtering |
|---|---:|---:|---:|---|
| e6 | 2,651 | 1,421,661 | 32 | Actual intervals only |
| e4 + e2 | 264 | 502,492 | 64 | Whole target |
| e5 + e1 | 727 | 454,625 | 0 | Whole target |
| o2 + o2 + e2 | 50 | 275,476 | 0 | Whole target |
| e2 + e2 + e2 | 41 | 762,756 | 16 | Whole target |
| o2 + o3 + e1 | 79 | 730,608 | 0 | Whole target, suffix DP |

The relative-bit-mask and independent explicit-class splices agree on complete depth vectors and cap rejection counts. No state has a twelfth chain. The depth-eleven residues are 22 holes and 43 rows for e6, and 14 holes and 31 rows for e4+e2 and e2+e2+e2. Earlier incomplete searches are not used as certificates.

The seven quotas remaining at this stage were even `1+1+1+1+1+1`, `2+1+1+1+1`, `2+2+1+1`, `3+1+1+1`, `3+2+1`, `4+1+1`, and mixed `o2+o2+e1+e1`.

```sh
node research/dot/verify-residual17-w102-cap-splice.js capD.txt capD_r.txt
```

The replay rebuilds the combined cap overlay from the pinned tables. An optional last argument selects one verified quota.
