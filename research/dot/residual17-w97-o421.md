# Exclude the odd-four even-two even-one quota

There is no candidate with one odd-hole shortfall-four chain, one even-hole shortfall-two chain, and one even-hole shortfall-one chain, with every other chain saturated. This concerns only the fixed open nonborrowed retained sequence model at H=37 and V=35, with ten chains at W91 and eleven at W97.

The [dual target segment verifier](residual17-w97-o241.md) reduces 287 raw templates to 193 before the contiguous segment test. That test rejects 0 additional templates in the W91 target and 0 in W97. The two exact occupancy modes produce identical complete results with 1,138,484 union visits per mode. Neither target reaches a complete candidate or the visit cap.

| Target | Flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W91 | 472,985 | 8 |
| W97 | 1,138,484 | 9 |

This closes the second of the three odd-shortfall-four quotas. This accounts for 17 of 21 quotas in each fixed lane. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w97-o421.js capD.txt
```
