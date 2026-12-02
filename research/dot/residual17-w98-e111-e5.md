# Exclude even shortfalls one, one, one and five at W92 and W98

Neither W92 nor W98 can have three even-hole shortfall-one chains and one even-hole shortfall-five chain with all other chains saturated. This concerns the fixed open nonborrowed retained sequence model at H=38 and V=35. W92 has ten chains and 118 rows; W98 has eleven chains and 123 rows.

The [dual segment verifier](residual17-w98-o2222.md) retains 624 of 727 raw templates; its contiguous segment test removes another 30 in each target. Orient the marked resource word by reversal as in the [preceding quota](residual17-w98-e2-e33.md). Each token is 64 times the zero-based index in order e1, e5 plus the hole count. The single e5 mark cannot be first under this orientation. Five disjoint groups partition all six possible first tokens.

Bitset and literal occupancy give identical complete results in all groups, with no completed candidate and no cap hit. Prefixes before the first mark may count in more than one group.

| Target | Sum of flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W92 | 1,291,907 | 8 |
| W98 | 2,989,074 | 8 |

The sum of union visits is 2,989,074 per mode. This closes the eleventh of 22 all-even quotas and brings both fixed lanes to 29 of 40 typed quotas excluded. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w98-e111-e5.js capD.txt
node research/dot/verify-residual17-w98-e111-e5.js capD.txt 8,10
```
