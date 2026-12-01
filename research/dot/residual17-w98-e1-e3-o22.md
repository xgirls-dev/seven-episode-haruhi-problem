# Exclude two odd shortfalls two with even shortfalls one and three

Neither W92 nor W98 can have two odd-hole shortfall-two chains, an even-hole shortfall-one chain, and an even-hole shortfall-three chain, with all other chains saturated. This concerns only the fixed open nonborrowed retained sequence model at H=38 and V=35, with ten chains at W92 and eleven at W98.

The [dual target segment verifier](residual17-w98-o2222.md) reduces 108 raw templates to 102 before the contiguous segment test. That test rejects 0 additional templates in the W92 target and 0 in W98. The two exact occupancy modes produce identical complete results with 627,448 union visits per mode. Neither target reaches a complete candidate or the visit cap.

| Target | Flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W92 | 224,866 | 7 |
| W98 | 627,448 | 8 |

This closes the eleventh of the 17 two-odd quotas. This accounts for 12 of 40 quotas in each fixed lane. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w98-e1-e3-o22.js capD.txt
```
