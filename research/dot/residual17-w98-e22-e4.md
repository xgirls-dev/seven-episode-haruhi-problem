# Exclude even shortfalls two, two and four at W92 and W98

Neither W92 nor W98 can have two even-hole shortfall-two chains and one even-hole shortfall-four chain while every other chain is saturated. This is for the fixed open nonborrowed retained sequence model at H=38 and V=35. W92 has ten chains and 118 rows; W98 has eleven chains and 123 rows.

The [dual segment verifier](residual17-w98-o2222.md) retains 255 of 264 raw templates. Its contiguous segment test removes another six in each target. As in the [preceding even quota](residual17-w98-e1-e3-e4.md), reverse the sequence if necessary to orient the marked resource word canonically. Its tokens are 64 times the zero-based mark index in order e2, e4 plus the hole count. With two e2 marks, e4 cannot be first in a canonical resource word. Six disjoint shard groups partition all eight first tokens enumerated by the verifier.

Bitset and literal occupancy agree exactly in every group. No completed candidate or cap hit occurred. A stable prefix can be counted in multiple groups, so these are sums of group visits.

| Target | Sum of flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W92 | 918,209 | 8 |
| W98 | 1,864,156 | 9 |

The sum of union visits is 1,951,560 per mode. This closes the ninth of 22 all-even quotas and brings both fixed lanes to 27 of 40 typed quotas excluded. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w98-e22-e4.js capD.txt
node research/dot/verify-residual17-w98-e22-e4.js capD.txt 12,14
```
