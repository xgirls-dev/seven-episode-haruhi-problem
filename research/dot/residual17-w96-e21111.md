# The e2+e1+e1+e1+e1 quota at W90 and W96

This excludes a nonborrowed open sequence of retained value 35 with 36 holes and one even shortfall-two chain plus four even shortfall-one chains. For W90 the target has ten chains, nine links and 116 rows; for W96 it has eleven chains, ten links and 121 rows. All other chains are saturated.

## Two exact targets in the same traversal

A branch carries a separate eligibility flag for each target. After adding a chain, it checks the exact typed multiplicities and attainable remaining hole sums for that target's own number of remaining saturated chains. It applies the [proved terminal-row constraints](residual17-terminal-row-trim.md) separately (at least four blocks at each end for W90, full endpoint rows for W96). It visits a target leaf only when the row and hole resources are exact. No W90 result is inferred by padding a W96 search that used stronger endpoint rules.

The [marked resource word](residual17-w96-even-three-equal.md) is still quotiented by exact reversal, omitting saturated chains from the comparison. All words possible arithmetically for W90 are present in the W96 word table because one could add a saturated zero-hole chain to the arithmetic only. The shorter target's own suffix resources are always checked afterward. For an e2+e2+e2 control, the two flags reproduce the complete standalone depth and post-mark vectors, with **607,797** visited W90 states and **1,329,670** visited W96 states. The union has 1,329,670 states on that control.

## Exhaustive first-mark scopes

A first positive mark has token `64i+h`, with h its holes and i=0 for e2, i=1 for e1. The full canonical arithmetic inventory is `[0,2,4,6,8,10,12,14,64,66,68,70,72,74]`. Partition it into the following four disjoint groups. Every full solution must have a token in one group. Prefixes before the first mark can repeat between groups, so visits are shown per group rather than as a count of distinct global prefixes.

| First token group | W90 visits | W96 visits | Union visits |
| --- | ---: | ---: | ---: |
| 0, 2, 4, 6, 8, 10, 12, 14 | 934,189 | 1,907,008 | 1,907,008 |
| 64 | 488,179 | 1,157,249 | 1,157,249 |
| 66, 68 | 1,300,506 | 2,779,706 | 2,779,706 |
| 70, 72, 74 | 377,139 | 634,187 | 634,187 |

For each group the bit-set relative-link and independent all-24 literal-seam modes agree, including at all depths after every mark. No cap occurs and neither target has a complete candidate in any group.

This is the fifteenth of sixteen typed quotas in each fixed W90 and W96 lane. Only e1+e1+e1+e1+e1+e1 remains. As a consequence, of the [three possible W97 five-block-deletion profiles](residual17-w97-five-transfer.md), only o2+e1+e1+e1+e1+e1 is still unexcluded by deletion; its only eligible removable row is in the o2 chain. These are local exact exclusions and do not change the unrestricted length range.

```sh
node research/dot/verify-residual17-w96-e21111.js capD.txt
```

Append a shard index 0–3 to replay that group. The verifier still checks the complete first-token inventory and the standalone-versus-union control.
