# Exclude two odd shortfalls two with even shortfalls one, one and two

Neither W92 nor W98 can have two odd-hole shortfall-two chains, two even-hole shortfall-one chains, and one even-hole shortfall-two chain with every other chain saturated. This concerns only the fixed open nonborrowed retained sequence model at H=38 and V=35, with ten chains at W92 and eleven at W98.

The [dual target segment verifier](residual17-w98-o2222.md) reduces 65 raw templates to 59 before the contiguous segment test. That test rejects 0 additional templates in the W92 target and 0 in W98. The two exact occupancy modes produce identical complete results with 1,512,214 union visits per mode. Neither target reaches a complete candidate or the visit cap.

| Target | Flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W92 | 523,185 | 7 |
| W98 | 1,495,352 | 8 |

This closes the fifteenth of the 17 two-odd quotas. This accounts for 16 of 40 quotas in each fixed lane. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w98-e11-e2-o22.js capD.txt
```
