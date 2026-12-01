# Exclude a single even shortfall-eight chain at W92 and W98

Neither W92 nor W98 can have one even-hole shortfall-eight chain while every other chain is saturated. This concerns only the fixed open nonborrowed retained sequence model at H=38 and V=35, with ten chains at W92 and eleven at W98.

The [dual target segment verifier](residual17-w98-o2222.md) reduces 28,410 raw templates to 17,716 before the contiguous segment test. That test rejects 581 additional templates in the W92 target and 657 in W98. The two exact occupancy modes produce identical complete results with 65,237 union visits per mode. Neither target reaches a complete candidate or the visit cap.

| Target | Flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W92 | 37,933 | 7 |
| W98 | 62,477 | 8 |

This closes the first of the 22 all-even quotas. This accounts for 19 of 40 quotas in each fixed lane. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w98-e8.js capD.txt
```
