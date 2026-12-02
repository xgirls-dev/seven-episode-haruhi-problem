# Exclude even shortfalls one, one, one, one and four at W92 and W98

Neither W92 nor W98 can have four even-hole shortfall-one chains and one even-hole shortfall-four chain with all other chains saturated. This is for fixed open nonborrowed retained sequences at H=38 and V=35. W92 has ten chains and 118 rows; W98 has eleven chains and 123 rows.

The [dual segment verifier](residual17-w98-o2222.md) retains 232 of 241 raw templates. The contiguous segment test removes another six in each target. Orient the marked resource word by reversal as in the [preceding quota](residual17-w98-e2222.md). The mark order here is e1, e4. The one e4 mark cannot be first in the canonical orientation, because it would reverse to a word that begins with e1. Five disjoint groups partition all six first tokens.

Bitset and literal occupancy gave exactly matching complete results, without a completed candidate or a visit cap hit. Stable prefixes may count in multiple groups.

| Target | Sum of flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W92 | 1,520,728 | 8 |
| W98 | 3,905,589 | 9 |

The sum of union visits is 3,905,589 per mode. This closes the sixteenth of 22 all-even quotas and brings both fixed lanes to 34 of 40 typed quotas excluded. The unrestricted interval remains 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w98-e1111-e4.js capD.txt
node research/dot/verify-residual17-w98-e1111-e4.js capD.txt 8,10
```
