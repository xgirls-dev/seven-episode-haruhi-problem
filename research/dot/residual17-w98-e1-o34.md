# Exclude odd shortfalls three and four with even shortfall one

Neither W92 nor W98 can have one odd-hole shortfall-three chain, one odd-hole shortfall-four chain, and one even-hole shortfall-one chain while every other chain is saturated. This concerns only the fixed open nonborrowed retained sequence model at H=38 and V=35, with ten chains at W92 and eleven at W98.

The [dual target segment verifier](residual17-w98-o2222.md) reduces 301 raw templates to 177 before the contiguous segment test. That test rejects 0 additional templates in the W92 target and 0 in W98. The two exact occupancy modes produce identical complete results with 525,749 union visits per mode. Neither target reaches a complete candidate or the visit cap.

| Target | Flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W92 | 233,813 | 8 |
| W98 | 525,749 | 8 |

This closes the ninth of the 17 two-odd quotas. This accounts for 10 of 40 quotas in each fixed lane. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w98-e1-o34.js capD.txt
```
