# Exclude the final weight-91 and weight-97 value-35 quota

There is no candidate with one odd-hole shortfall-six chain and one even-hole shortfall-one chain, with every other chain saturated. This concerns only the fixed open nonborrowed retained sequence model at H=37 and V=35, with ten chains at W91 and eleven at W97.

The [dual target segment verifier](residual17-w97-o241.md) reduces 2,870 raw templates to 2,003 before the contiguous segment test. That test rejects 0 additional templates in the W91 target and 34 in W97. The two exact occupancy modes produce identical complete results with 406,312 union visits per mode. Neither target reaches a complete candidate or the visit cap.

| Target | Flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W91 | 208,073 | 8 |
| W97 | 352,534 | 9 |

This completes the fixed value-35 profiles for both targets. This accounts for 21 of 21 quotas in each fixed lane. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w97-o61.js capD.txt
```
