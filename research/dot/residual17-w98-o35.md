# Exclude odd shortfalls three and five at W92 and W98

There is no candidate with one odd-hole shortfall-three chain, one odd-hole shortfall-five chain, and all other chains saturated. This concerns only the fixed open nonborrowed retained sequence model at H=38 and V=35, with ten chains at W92 and eleven at W98.

The [dual target segment verifier](residual17-w98-o2222.md) reduces 1,001 raw templates to 667 before the contiguous segment test. That test rejects 0 additional templates in the W92 target and 4 in W98. The two exact occupancy modes produce identical complete results with 77,673 union visits per mode. Neither target reaches a complete candidate or the visit cap.

| Target | Flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W92 | 41,216 | 7 |
| W98 | 77,055 | 8 |

This excludes the second of 17 two-odd quotas. This accounts for 3 of 40 quotas in each fixed lane. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w98-o35.js capD.txt
```
