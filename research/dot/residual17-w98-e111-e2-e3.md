# Exclude even shortfalls one, one, one, two and three at W92 and W98

Neither W92 nor W98 can have three even-hole shortfall-one chains, one even-hole shortfall-two chain and one even-hole shortfall-three chain with all other chains saturated. This concerns fixed open nonborrowed retained sequences at H=38 and V=35. W92 has ten chains and 118 rows; W98 has eleven chains and 123 rows.

The [dual segment verifier](residual17-w98-o2222.md) retains all 137 raw templates. The contiguous segment test removes none. Orient the marked resource word by reversal as in the [preceding quota](residual17-w98-e1111-e4.md). The mark order here is e1, e2, e3. Ten disjoint groups partition all 14 first tokens.

Both occupancy modes agree exactly on every group, without a completed candidate or a visit cap hit. Unmarked prefixes may count in more than one group.

| Target | Sum of flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W92 | 4,752,840 | 8 |
| W98 | 12,323,924 | 9 |

The sum of union visits is 12,414,792 per mode. This closes the seventeenth of 22 all-even quotas and brings both fixed lanes to 35 of 40 typed quotas excluded. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w98-e111-e2-e3.js capD.txt
node research/dot/verify-residual17-w98-e111-e2-e3.js capD.txt 76,78
```
