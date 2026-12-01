# Exclude the odd-five two-even-one quota

There is no candidate with one odd-hole shortfall-five chain and two even-hole shortfall-one chains, with every other chain saturated. This concerns only the fixed open nonborrowed retained sequence model at H=37 and V=35, with ten chains at W91 and eleven at W97.

The [dual target segment verifier](residual17-w97-o241.md) reduces 964 raw templates to 660 before the contiguous segment test. That test rejects 0 additional templates in the W91 target and 4 in W97. The two exact occupancy modes produce identical complete results with 1,418,975 union visits per mode. Neither target reaches a complete candidate or the visit cap.

| Target | Flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W91 | 606,810 | 8 |
| W97 | 1,417,490 | 8 |

This closes the first of the two odd-shortfall-five quotas. This accounts for 19 of 21 quotas in each fixed lane. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w97-o511.js capD.txt
```
