# Exclude odd shortfalls two and six at W92 and W98

There is no candidate with one odd-hole shortfall-two chain, one odd-hole shortfall-six chain, and all other chains saturated. This concerns only the fixed open nonborrowed retained sequence model at H=38 and V=35, with ten chains at W92 and eleven at W98.

The [dual target segment verifier](residual17-w98-o2222.md) reduces 2,864 raw templates to 1,991 before the contiguous segment test. That test rejects 6 additional templates in the W92 target and 34 in W98. The two exact occupancy modes produce identical complete results with 51,344 union visits per mode. Neither target reaches a complete candidate or the visit cap.

| Target | Flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W92 | 27,524 | 7 |
| W98 | 51,086 | 8 |

This closes the third two-odd quota and the last with no even marks. This accounts for 4 of 40 quotas in each fixed lane. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w98-o26.js capD.txt
```
