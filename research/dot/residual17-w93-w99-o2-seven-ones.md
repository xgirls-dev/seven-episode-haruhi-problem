# Exclude one odd shortfall two and seven even shortfall ones at W93 and W99

At H=39 and V=35, an open nonborrowed retained sequence cannot have one odd-hole shortfall-two chain, seven even-hole shortfall-one chains, and all other chains saturated. W93 has nine weight-four links and 119 rows. W99 has ten links and 124 rows.

## Boundary rules

A [removable five-block row](residual17-five-block-bypass.md) would preserve value while lowering H by one. This is impossible in either target by the [complete W92/W98 result](residual17-w92-w98-coverage.md). Multirow endpoint trimming by x holes instead leaves value 34+x. The W93 endpoint mask permits 0, 2, 3 and 4 holes; a W99 multirow endpoint permits only zero, from the W96 through W98 caps and the pinned overlay. A single-row endpoint is not subjected to these multirow masks.

The ten-link endpoint logic also reduces the general W99 question of any V≥35 to exactly V=35. For V≥36, total shortfall is at most eight. Two single-row endpoints would cost at least eight even if both are complete rows. Because H=39 is odd, there must be an odd-hole chain. If it is an endpoint, that endpoint costs at least six; otherwise it adds at least two to the endpoint total. Either possibility would spend at least ten. There is therefore a multirow endpoint, and its full outer row can be removed to reduce value by one, without changing H or the link count. This descent does not preserve the quota, so the result here still excludes only one exact value-35 quota.

## Replay

The [earlier segment search](residual17-w98-o2222.md) is adapted to the new holes and parity. Both local catalogue constructions agree on 21 templates. The contiguous segment test removes none in this quota. The marked resource word is oriented by reversal; two disjoint groups cover all six first tokens. The bitset and literal occupancy runs agree on all 591,266 summed union visits per mode, of which 169,710 are flagged for W93 and 591,266 for W99. Both lanes stop at depths 8 and 9 respectively, below the required 10 and 11. Trimming did not test any complement because no full retained candidate was found. Missing and duplicate shard controls were rejected.

```sh
node research/dot/verify-residual17-w93-w99-o2-seven-ones.js capD.txt
```

No unrestricted bound change: the interval remains 5,901 to 5,905.
