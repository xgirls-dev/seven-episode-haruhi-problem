# Exclude even shortfalls three and five at W92 and W98

Neither W92 nor W98 can have one even-hole shortfall-three chain and one even-hole shortfall-five chain while every other chain is saturated. This concerns only the fixed open nonborrowed retained sequence model at H=38 and V=35, with ten chains at W92 and eleven at W98.

The [dual target segment verifier](residual17-w98-o2222.md) reduces 793 raw templates to 690 before the contiguous segment test. That test rejects 30 additional templates in the W92 target and 30 in W98. The two exact occupancy modes produce identical complete results with 279,432 union visits per mode. Neither target reaches a complete candidate or the visit cap.

| Target | Flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W92 | 157,242 | 7 |
| W98 | 277,109 | 8 |

This closes the fourth of the 22 all-even quotas. This accounts for 22 of 40 quotas in each fixed lane. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w98-e3-e5.js capD.txt
```
