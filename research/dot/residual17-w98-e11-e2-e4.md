# Exclude even shortfalls one, one, two and four at W92 and W98

Neither W92 nor W98 can have two even-hole shortfall-one chains, one even-hole shortfall-two chain and one even-hole shortfall-four chain while all other chains are saturated. This is for fixed open nonborrowed retained sequences at H=38 and V=35. W92 has ten chains and 118 rows; W98 has eleven chains and 123 rows.

The [dual segment verifier](residual17-w98-o2222.md) retains 270 of 279 raw templates; the contiguous segment test removes another six in each target. Orient the marked resource word by reversal as in the [preceding quota](residual17-w98-e111-e5.md). The first token is 64 times the zero-based mark index in order e1, e2, e4 plus its hole count. Ten disjoint groups partition all 14 possible first tokens.

Bitset and literal occupancy modes give exactly matching complete results in each group. No completed candidate or cap hit occurred. Stable prefixes can count in more than one group, so the table contains sums of group visits.

| Target | Sum of flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W92 | 3,026,631 | 8 |
| W98 | 7,019,768 | 9 |

The sum of union visits is 7,087,374 per mode. This closes the twelfth of 22 all-even quotas and brings both fixed lanes to 30 of 40 typed quotas excluded. The unrestricted interval is unchanged at 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w98-e11-e2-e4.js capD.txt
node research/dot/verify-residual17-w98-e11-e2-e4.js capD.txt 76,78
```
