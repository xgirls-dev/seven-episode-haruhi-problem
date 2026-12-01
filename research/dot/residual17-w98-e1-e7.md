# Exclude even shortfalls one and seven at W92 and W98

Neither W92 nor W98 can have one even-hole shortfall-one chain and one even-hole shortfall-seven chain while all other chains are saturated. This concerns only the fixed open nonborrowed retained sequence model at H=38 and V=35, with ten chains at W92 and eleven at W98.

The [dual target segment verifier](residual17-w98-o2222.md) reduces 9,072 raw templates to 5,801 before the contiguous segment test. That test rejects 222 additional templates in the W92 target and 232 in W98. The two exact occupancy modes produce identical complete results with 194,741 union visits per mode. Neither target reaches a complete candidate or the visit cap.

| Target | Flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W92 | 116,573 | 8 |
| W98 | 191,500 | 9 |

This closes the second of the 22 all-even quotas. This accounts for 20 of 40 quotas in each fixed lane. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w98-e1-e7.js capD.txt
```
