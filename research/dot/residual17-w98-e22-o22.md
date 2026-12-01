# Exclude four shortfall-two chains at W92 and W98

Neither target can have two even-hole and two odd-hole shortfall-two chains while every other chain is saturated. This concerns only the fixed open nonborrowed retained sequence model at H=38 and V=35, with ten chains at W92 and eleven at W98.

The [dual target segment verifier](residual17-w98-o2222.md) reduces 50 raw templates to 44 before the contiguous segment test. That test rejects 0 additional templates in the W92 target and 0 in W98. The two exact occupancy modes produce identical complete results with 416,241 union visits per mode. Neither target reaches a complete candidate or the visit cap.

| Target | Flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W92 | 149,291 | 7 |
| W98 | 407,068 | 8 |

This closes the eighth of the 17 two-odd quotas. This accounts for 9 of 40 quotas in each fixed lane. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w98-e22-o22.js capD.txt
```
