# Exclude even shortfalls one, two, two and three at W92 and W98

Neither W92 nor W98 can have one even-hole shortfall-one chain, two even-hole shortfall-two chains and one even-hole shortfall-three chain with all other chains saturated. This is for fixed open nonborrowed retained sequences at H=38 and V=35. W92 has ten chains and 118 rows; W98 has eleven chains and 123 rows.

The [dual segment verifier](residual17-w98-o2222.md) retains all 137 raw templates for this quota. The contiguous segment test removes none. The [preceding quota](residual17-w98-e11-e33.md) describes the resource-word orientation. The mark order here is e1, e2, e3. Ten disjoint groups partition all 14 possible first tokens.

Both occupancy modes give exactly matching complete results for each group, without a complete candidate or a visit cap hit. Prefixes before the first mark may count in multiple groups.

| Target | Sum of flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W92 | 4,183,336 | 8 |
| W98 | 9,694,162 | 9 |

The sum of union visits is 10,014,688 per mode. This closes the fourteenth of 22 all-even quotas and brings both fixed lanes to 32 of 40 typed quotas excluded. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w98-e1-e22-e3.js capD.txt
node research/dot/verify-residual17-w98-e1-e22-e3.js capD.txt 76,78
```
