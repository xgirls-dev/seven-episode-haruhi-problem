# Exclude two odd shortfalls two and an even shortfall four at W92 and W98

There is no candidate with two odd-hole shortfall-two chains, one even-hole shortfall-four chain, and all other chains saturated. This concerns only the fixed open nonborrowed retained sequence model at H=38 and V=35, with ten chains at W92 and eleven at W98.

The [dual target segment verifier](residual17-w98-o2222.md) reduces 235 raw templates to 220 before the contiguous segment test. That test rejects 6 additional templates in the W92 target and 6 in W98. The two exact occupancy modes produce identical complete results with 150,100 union visits per mode. Neither target reaches a complete candidate or the visit cap.

| Target | Flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W92 | 50,089 | 7 |
| W98 | 150,100 | 8 |

This closes the fourth of 17 two-odd quotas. This accounts for 5 of 40 quotas in each fixed lane. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w98-e4-o22.js capD.txt
```
