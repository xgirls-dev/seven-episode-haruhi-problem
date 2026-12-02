# Exclude even shortfalls one, one, one, one, two and two at W92 and W98

Neither W92 nor W98 can have four even-hole shortfall-one chains and two even-hole shortfall-two chains with all other chains saturated. The scope is fixed open nonborrowed retained sequences at H=38 and V=35: ten chains and 118 rows at W92, eleven chains and 123 rows at W98.

The [dual segment verifier](residual17-w98-o2222.md) retains all 56 raw templates. Its contiguous segment test removes none. Orient the marked resource word by reversal as in the [preceding quota](residual17-w98-e11111-e3.md). The mark order is e1, e2. Eight disjoint groups partition all fourteen first tokens.

The bitset and literal occupancy runs agree exactly in every group, with no completed candidate or visit cap hit. Unmarked prefixes can contribute to more than one group; the sums are not counts of distinct prefixes.

| Target | Sum of flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W92 | 3,217,649 | 8 |
| W98 | 8,648,990 | 8 |

There are 8,731,906 union visits summed across groups per mode. This excludes 20 of 22 all-even quotas and 38 of 40 typed quotas in these two fixed lanes. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w98-e1111-e22.js capD.txt
node research/dot/verify-residual17-w98-e1111-e22.js capD.txt 10,72,74,76,78
```
