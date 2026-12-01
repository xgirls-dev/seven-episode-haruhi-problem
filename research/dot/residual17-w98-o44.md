# Exclude two odd shortfall-four chains at W92 and W98

There is no candidate with two odd-hole shortfall-four chains and all other chains saturated. This concerns only the fixed open nonborrowed retained sequence model at H=38 and V=35, with ten chains at W92 and eleven at W98.

The [dual target segment verifier](residual17-w98-o2222.md) reduces 234 raw templates to 140 before the contiguous segment test. That test rejects 0 additional templates in the W92 target and 0 in W98. The two exact occupancy modes produce identical complete results with 131,863 union visits per mode. Neither target reaches a complete candidate or the visit cap.

| Target | Flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W92 | 65,282 | 7 |
| W98 | 131,536 | 8 |

This excludes the first of 17 two-odd quotas. This accounts for 2 of 40 quotas in each fixed lane. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w98-o44.js capD.txt
```
