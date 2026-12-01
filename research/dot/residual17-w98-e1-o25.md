# Exclude odd shortfalls two and five with even shortfall one

Neither W92 nor W98 can have one odd-hole shortfall-two chain, one odd-hole shortfall-five chain, and one even-hole shortfall-one chain while every other chain is saturated. This concerns only the fixed open nonborrowed retained sequence model at H=38 and V=35, with ten chains at W92 and eleven at W98.

The [dual target segment verifier](residual17-w98-o2222.md) reduces 973 raw templates to 663 before the contiguous segment test. That test rejects 0 additional templates in the W92 target and 4 in W98. The two exact occupancy modes produce identical complete results with 473,166 union visits per mode. Neither target reaches a complete candidate or the visit cap.

| Target | Flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W92 | 194,030 | 8 |
| W98 | 473,034 | 9 |

This closes the tenth of the 17 two-odd quotas. This accounts for 11 of 40 quotas in each fixed lane. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w98-e1-o25.js capD.txt
```
