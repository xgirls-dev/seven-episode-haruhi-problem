# Close o2+e3+e1+e1 at W91 and W97 using real suffix caps

This is an exact exclusion in the fixed nonborrowed open value-35 lanes with 37 holes: W91 has ten chains, nine weight-four links and 117 rows; W97 has eleven chains, ten links and 122 rows. The positive types are one odd shortfall-two chain, one even shortfall-three chain and two even shortfall-one chains. All other chains are saturated.

The [complete W90/W96 lanes](residual17-w90-w96-complete.md) forbid deletable five-block rows at each target. No chain in this quota is a singleton row, so this applies to every five-block row. Literal normalized catalogues with and without interval caps agree before filtering: 102 of 108 templates survive. The known [terminal trim](residual17-terminal-row-trim.md) allows at most three holes in each multirow outer row at W91, and at most one at W97. At W97 that row must in fact be full, since a five-block row is forbidden.

## Separate suffix caps inside one geometric traversal

For any real suffix of n chains, h holes and total shortfall D, its rows sum to `5n+2h−D`. Hence its value is `5+h−D` and it has n−1 links. Each of the two target flags requires this value not to exceed the pinned cap for its own n−1 and h. This tests the actual suffix a completion would require; it does not treat an ungenerated continuation as physically present. A failed suffix cap clears only the applicable target flag.

The common resource reversal is complete because [reversing actual blocks](residual17-w96-mixed-three-mark.md) preserves every mark's holes, shortfall and class distinctness. The W97 arithmetic table contains every W91 marked word: it permits one extra zero-hole saturated chain. But each applicable target checks its own remaining resources, endpoint restrictions and suffix caps. There is no virtual inference from the stronger W97 search to W91.

As a control at the previously excluded `o2+o2+o3` quota, the uncapped dual replay matches independent direct N10 and N11 depth and post-mark vectors. The suffix cap cuts union visits from **53,028 to 24,453** on that control, preserving zero leaves. These are visited state counts, not a runtime claim.

## Exact result

| Target | Visits per mode | Deepest after all marks |
| --- | ---: | ---: |
| W91 | 461,483 | 8 |
| W97 | 1,268,788 | 8 |

There are 1,268,788 union-prefix visits in each mode. Relative-link bit occupancy and all-24 literal-link occupancy match the full vectors, with no candidate or truncation. This closes the seventh of 21 typed quotas in each fixed lane, with no change to the unrestricted numerical bounds.

```sh
node research/dot/verify-residual17-w97-suffix-dual.js capD.txt
```

The checker pins capD and the overlay, reproduces the direct-target control, and then independently replays both geometric modes on this quota.
