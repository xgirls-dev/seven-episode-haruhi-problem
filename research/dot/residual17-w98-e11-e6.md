# Exclude even shortfalls one, one and six at W92 and W98

Neither W92 nor W98 can have two even-hole shortfall-one chains and one even-hole shortfall-six chain while every other chain is saturated. This concerns only the fixed open nonborrowed retained sequence model at H=38 and V=35, with ten chains at W92 and eleven at W98.

The [dual target segment verifier](residual17-w98-o2222.md) reduces 2,666 raw templates to 1,908 before the contiguous segment test. That test rejects 88 additional templates in the W92 target and 88 in W98. The two exact occupancy modes produce identical complete results with 1,648,399 union visits per mode. Neither target reaches a complete candidate or the visit cap.

| Target | Flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W92 | 730,631 | 8 |
| W98 | 1,648,399 | 8 |

This closes the sixth of the 22 all-even quotas. This accounts for 24 of 40 quotas in each fixed lane. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w98-e11-e6.js capD.txt
```
