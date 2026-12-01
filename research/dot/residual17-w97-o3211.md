# Exclude the odd-three even-two two-even-one quota

There is no candidate with one odd-hole shortfall-three chain, one even-hole shortfall-two chain, and two even-hole shortfall-one chains, with all other chains saturated. This concerns only the fixed open nonborrowed retained sequence model at H=37 and V=35, with ten chains at W91 and eleven at W97.

The [dual target segment verifier](residual17-w97-o241.md) reduces 108 raw templates to 78 before the contiguous segment test. That test rejects 0 additional templates in the W91 target and 0 in W97. The two exact occupancy modes produce identical complete results with 2,155,291 union visits per mode. Neither target reaches a complete candidate or the visit cap.

| Target | Flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W91 | 810,154 | 8 |
| W97 | 2,155,291 | 9 |

This closes the second of the five single odd-shortfall-three quotas. This accounts for 12 of 21 quotas in each fixed lane. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w97-o3211.js capD.txt
```
