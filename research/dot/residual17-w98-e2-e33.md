# Exclude even shortfalls two, three and three at W92 and W98

Neither W92 nor W98 can have one even-hole shortfall-two chain and two even-hole shortfall-three chains with all other chains saturated. Both targets are in the fixed open nonborrowed retained sequence model at H=38 and V=35. W92 has ten chains and 118 rows; W98 has eleven chains and 123 rows.

The [dual segment verifier](residual17-w98-o2222.md) retains all 122 raw templates in this quota; the contiguous segment test removes none. As in the [preceding even quota](residual17-w98-e22-e4.md), orient the marked resource word by reversal. Each token is 64 times the zero-based mark index in order e2, e3 plus the hole count. Ten disjoint shard groups partition all 17 possible first tokens.

Bitset and literal occupancy give identical complete results in each group. No candidate completed or reached the cap. Prefixes before the first mark may count in multiple groups, so visit counts are group sums.

| Target | Sum of flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W92 | 1,028,323 | 8 |
| W98 | 2,196,729 | 9 |

The sum of union visits is 2,242,440 per mode. This closes the tenth of 22 all-even quotas and brings both fixed lanes to 28 of 40 typed quotas excluded. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w98-e2-e33.js capD.txt
node research/dot/verify-residual17-w98-e2-e33.js capD.txt 78,80
```
