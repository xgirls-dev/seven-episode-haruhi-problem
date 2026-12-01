# Close the odd-shortfall-five family in both fixed lanes

There is no candidate with one odd-hole shortfall-five chain and one even-hole shortfall-two chain, with every other chain saturated. This concerns only the fixed open nonborrowed retained sequence model at H=37 and V=35, with ten chains at W91 and eleven at W97.

The [dual target segment verifier](residual17-w97-o241.md) reduces 987 raw templates to 683 before the contiguous segment test. That test rejects 0 additional templates in the W91 target and 4 in W97. The two exact occupancy modes produce identical complete results with 370,397 union visits per mode. Neither target reaches a complete candidate or the visit cap.

| Target | Flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W91 | 185,287 | 8 |
| W97 | 369,025 | 8 |

This closes the second and last odd-shortfall-five quota. This accounts for 20 of 21 quotas in each fixed lane. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w97-o52.js capD.txt
```
