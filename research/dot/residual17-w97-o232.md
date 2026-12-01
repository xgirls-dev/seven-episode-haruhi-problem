# The o2+e3+e2 quota at W91 and W97

This closes the fixed open, nonborrowed value-35 quota with one odd shortfall-two chain, one even shortfall-three chain and one even shortfall-two chain at 37 holes. W91 has ten chains, nine links and 117 rows; W97 has eleven chains, ten links and 122 rows. All other chains are saturated.

The [dual exact suffix verifier](residual17-w97-o2311.md) applies the established no-five and endpoint conditions, resource reversal, and the real suffix cap for each target independently. Exact normalized catalogues agree before filtering. Of the 131 templates, 125 survive the five-block row prohibition.

| Target | Visits per mode | Deepest after all marks |
| --- | ---: | ---: |
| W91 | 176,267 | 8 |
| W97 | 441,025 | 9 |

Both exact occupancy modes match the full depth vectors. There are 441,025 union visits per mode, and neither target produces a complete candidate or hits the cap. No prefix transfer from W97 is used. This closes the eighth of 21 typed quotas in each fixed lane, not the unrestricted problem.

```sh
node research/dot/verify-residual17-w97-o232.js capD.txt
```
