# Exclude four even shortfall-two chains at W92 and W98

Neither W92 nor W98 can have four even-hole shortfall-two chains with all other chains saturated. This is for fixed open nonborrowed retained sequences at H=38 and V=35. W92 has ten chains and 118 rows; W98 has eleven chains and 123 rows.

The [dual segment verifier](residual17-w98-o2222.md) retains all 41 raw templates. The contiguous segment test removes none. The [preceding quota](residual17-w98-e1-e22-e3.md) describes the canonical resource-word orientation. With only e2 marks, the token is just the hole count. Six disjoint groups partition all eight possible first tokens.

Bitset and literal occupancy modes produced exactly matching complete results in every group, without a completed candidate or a visit cap hit. Stable prefixes may count in multiple groups.

| Target | Sum of flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W92 | 887,116 | 8 |
| W98 | 1,980,591 | 9 |

The sum of union visits is 2,084,452 per mode. This closes the fifteenth of 22 all-even quotas and brings both fixed lanes to 33 of 40 typed quotas excluded. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w98-e2222.js capD.txt
node research/dot/verify-residual17-w98-e2222.js capD.txt 12,14
```
