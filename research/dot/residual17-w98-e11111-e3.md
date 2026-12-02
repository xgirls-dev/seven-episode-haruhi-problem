# Exclude even shortfalls one, one, one, one, one and three at W92 and W98

Neither W92 nor W98 can have five even-hole shortfall-one chains and one even-hole shortfall-three chain with all other chains saturated. The scope is fixed open nonborrowed retained sequences at H=38 and V=35: ten chains and 118 rows at W92, eleven chains and 123 rows at W98.

The [dual segment verifier](residual17-w98-o2222.md) retains all 99 raw templates. Its contiguous segment test removes none. Orient the marked resource word by reversal as in the [preceding quota](residual17-w98-e11-e222.md). The mark order is e1, e3. Five groups partition all six first tokens.

The bitset and literal occupancy runs agree exactly in every group, with no completed candidate or visit cap hit. Unmarked prefixes can contribute to more than one group; the sums are not counts of distinct prefixes.

| Target | Sum of flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W92 | 1,422,393 | 7 |
| W98 | 3,847,734 | 8 |

There are 3,847,734 union visits summed across groups per mode. This excludes 19 of 22 all-even quotas and 37 of 40 typed quotas in these two fixed lanes. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w98-e11111-e3.js capD.txt
node research/dot/verify-residual17-w98-e11111-e3.js capD.txt 8,10
```
