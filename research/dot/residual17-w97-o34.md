# Close the odd-shortfall-three family in both fixed lanes

There is no candidate with one odd-hole shortfall-three chain and one even-hole shortfall-four chain, with every other chain saturated. This concerns only the fixed open nonborrowed retained sequence model at H=37 and V=35, with ten chains at W91 and eleven at W97.

The [dual target segment verifier](residual17-w97-o241.md) reduces 278 raw templates to 239 before the contiguous segment test. That test rejects 0 additional templates in the W91 target and 6 in W97. The two exact occupancy modes produce identical complete results with 67,400 union visits per mode. Neither target reaches a complete candidate or the visit cap.

| Target | Flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W91 | 35,079 | 8 |
| W97 | 67,074 | 9 |

This excludes the last of the five single odd-shortfall-three quotas. Together with the previously closed three-odd cases, neither lane can have an odd-hole shortfall-three chain. This accounts for 15 of 21 quotas in each fixed lane. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w97-o34.js capD.txt
```
