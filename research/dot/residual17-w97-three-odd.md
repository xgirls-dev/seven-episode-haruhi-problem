# The three-odd branch at W91 and W97

These are nonborrowed open sequences of retained value 35 and 37 holes, either ten chains at weight 91 and nine links or eleven chains at weight 97 and ten links. Their total shortfall is seven. Exactly three odd-hole chains must spend at least two each, leaving only the typed quotas `o2+o2+o2+e1` and `o2+o2+o3`. All other chains are saturated.

The [W90/W96 closure](residual17-w90-w96-complete.md) and the [five-block bypass](residual17-five-block-bypass.md) forbid any deletable five-block row at either target: one deletion preserves links and value, reduces holes to 36, and gives the corresponding impossible shorter-weight lane. In these quotas no chain can have just one row (it would need shortfall at least four), so no five-block row can occur at all.

Regenerate the normalized chain catalogue with and without interval caps and compare all literal entries. Filter out chains with a five-block row. Then run the exact typed suffix, resource reversal and global class-occupancy checks from the [W96 searches](residual17-w96-even-four-balanced.md).

| Positive types | Original normalized chains | After the five-block filter | Visits per mode | Deepest after all marks |
| --- | ---: | ---: | ---: | ---: |
| o2+o2+o2+e1 | 27 | 21 | 41,523 | 8 |
| o2+o2+o3 | 64 | 28 | 53,028 | 8 |

The relative-link bit mode and all-24 literal-link mode agree at every depth. Neither visits a complete candidate or hits its cap. Both have no depth-ten prefix once every mark is used. Any W91 candidate could be oriented and then arithmetically padded with one saturated zero-hole chain to enter the W97 replay; the five-block rule is valid separately at W91, and no W97-only endpoint pruning is used. Thus both three-odd branches are excluded. This does not transfer to W85, where the same five-block filter is not established.

Together with the [single odd shortfall-seven proof](residual17-w97-single-mark.md), this closes three of 21 typed quotas in each of these fixed lanes. The unrestricted numerical interval is unchanged.

```sh
node research/dot/verify-residual17-w97-three-odd.js capD.txt
```
