# Exclude even shortfalls one, one, three and three at W92 and W98

Neither W92 nor W98 can have two even-hole shortfall-one chains and two even-hole shortfall-three chains with all other chains saturated. This is for fixed open nonborrowed retained sequences at H=38 and V=35. W92 has ten chains and 118 rows; W98 has eleven chains and 123 rows.

The [dual segment verifier](residual17-w98-o2222.md) retains all 99 raw templates for this quota. The contiguous segment test removes none. The [preceding quota](residual17-w98-e11-e2-e4.md) gives the marked-resource orientation and shard construction. Here the mark order is e1, e3. Nine disjoint groups partition all 15 first tokens of the canonically oriented resource words.

The two occupancy representations agree exactly in every group, without a complete candidate or a visit cap hit. Stable prefixes can be counted in more than one group.

| Target | Sum of flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W92 | 1,932,903 | 8 |
| W98 | 4,518,307 | 8 |

The sum of union visits is 4,518,307 per mode. This closes the thirteenth of 22 all-even quotas and brings each of these two fixed lanes to 31 of 40 typed quotas excluded. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w98-e11-e33.js capD.txt
node research/dot/verify-residual17-w98-e11-e33.js capD.txt 78,80
```
