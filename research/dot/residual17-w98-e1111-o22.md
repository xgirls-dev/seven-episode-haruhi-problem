# Close all odd-hole quotas at weights 92 and 98

Neither W92 nor W98 can have two odd-hole shortfall-two chains and four even-hole shortfall-one chains while every other chain is saturated. This concerns only the fixed open nonborrowed retained sequence model at H=38 and V=35, with ten chains at W92 and eleven at W98.

The [dual target segment verifier](residual17-w98-o2222.md) reduces 27 raw templates to 21 before the contiguous segment test. That test rejects 0 additional templates in the W92 target and 0 in W98. The two exact occupancy modes produce identical complete results with 610,302 union visits per mode. Neither target reaches a complete candidate or the visit cap.

| Target | Flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W92 | 215,591 | None |
| W98 | 610,302 | 8 |

This closes the last two-odd quota. See the [coverage ledger](residual17-w98-odd-coverage.md) for all odd-hole quota exclusions. This accounts for 18 of 40 quotas in each fixed lane. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w98-e1111-o22.js capD.txt
```
