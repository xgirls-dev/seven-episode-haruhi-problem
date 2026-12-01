# Exclude two odd shortfall-three chains with even shortfall two

Neither W92 nor W98 can have two odd-hole shortfall-three chains and one even-hole shortfall-two chain while all other chains are saturated. This concerns only the fixed open nonborrowed retained sequence model at H=38 and V=35, with ten chains at W92 and eleven at W98.

The [dual target segment verifier](residual17-w98-o2222.md) reduces 93 raw templates to 63 before the contiguous segment test. That test rejects 0 additional templates in the W92 target and 0 in W98. The two exact occupancy modes produce identical complete results with 398,243 union visits per mode. Neither target reaches a complete candidate or the visit cap.

| Target | Flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W92 | 170,296 | 8 |
| W98 | 391,506 | 8 |

This closes the sixth of the 17 two-odd quotas. This accounts for 7 of 40 quotas in each fixed lane. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w98-e2-o33.js capD.txt
```
