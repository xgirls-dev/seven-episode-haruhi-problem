# Exclude odd shortfalls two and three with even shortfalls one and two

Neither W92 nor W98 can have one odd-hole shortfall-two chain, one odd-hole shortfall-three chain, an even-hole shortfall-one chain, and an even-hole shortfall-two chain, with all other chains saturated. This concerns only the fixed open nonborrowed retained sequence model at H=38 and V=35, with ten chains at W92 and eleven at W98.

The [dual target segment verifier](residual17-w98-o2222.md) reduces 117 raw templates to 81 before the contiguous segment test. That test rejects 0 additional templates in the W92 target and 0 in W98. The two exact occupancy modes produce identical complete results with 1,579,520 union visits per mode. Neither target reaches a complete candidate or the visit cap.

| Target | Flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W92 | 585,331 | 7 |
| W98 | 1,556,580 | 9 |

This closes the twelfth of the 17 two-odd quotas. This accounts for 13 of 40 quotas in each fixed lane. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w98-e1-e2-o23.js capD.txt
```
