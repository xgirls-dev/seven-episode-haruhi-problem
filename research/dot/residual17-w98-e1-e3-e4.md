# Exclude even shortfalls one, three and four at W92 and W98

Neither W92 nor W98 can have one even-hole chain of each shortfall 1, 3 and 4 with all other chains saturated. This is for the fixed open nonborrowed retained sequence model at H=38 and V=35. W92 has ten chains and 118 rows; W98 has eleven chains and 123 rows.

The [dual segment verifier](residual17-w98-o2222.md) retains 313 of 322 raw templates. The contiguous segment test removes another six in each target. As in the [preceding even quota](residual17-w98-e1-e2-e5.md), canonical reversal uses the resource word of marked chains alone. A token is 64 times the zero-based index in the order e1, e3, e4 plus the mark's hole count. Eleven disjoint groups partition the verifier's 15 possible first tokens.

Bitset and literal occupancy agree exactly in every group. No completed candidate or cap hit occurred. A stable prefix can count in multiple groups, so these are sums of group visits, not monolithic totals.

| Target | Sum of flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W92 | 1,081,874 | 8 |
| W98 | 2,255,005 | 9 |

The sum of union visits is 2,255,005 per mode. This closes the eighth of 22 all-even quotas and brings both fixed lanes to 26 of 40 typed quotas excluded. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w98-e1-e3-e4.js capD.txt
node research/dot/verify-residual17-w98-e1-e3-e4.js capD.txt 78,80
```
