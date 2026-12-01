# Exclude even shortfalls one, two and five at W92 and W98

Neither W92 nor W98 can have one even-hole chain of each shortfall 1, 2 and 5 with all other chains saturated. This concerns only the fixed open nonborrowed retained sequence model at H=38 and V=35. The two targets have ten and eleven chains, and 118 and 123 rows, respectively.

The [dual segment verifier](residual17-w98-o2222.md) retains 662 of 765 raw templates. Its contiguous segment test removes another 30 in each target. The first-resource token of a marked chain is 64 times its zero-based mark index in the order e1, e2, e5 plus its hole count. Reversal canonically orients this marked resource word; ordinary saturated chains can precede the first marked chain. The verifier enumerates the 14 possible first tokens before the search. Eleven disjoint groups partition those tokens, so ruling out every group rules out this quota.

Bitset and literal occupancy modes give identical complete results in every group, without a completed candidate or a cap hit. The table sums visits across groups; a prefix before the first mark may be counted in multiple groups.

| Target | Sum of flagged visits per mode | Greatest depth after all marks |
| --- | ---: | ---: |
| W92 | 1,228,647 | 8 |
| W98 | 2,343,864 | 9 |

The sum of union visits is 2,377,041 per mode. This excludes the seventh of 22 all-even quotas and brings both fixed lanes to 25 of 40 typed quotas excluded. The unrestricted interval stays 5,901 to 5,905.

Replay all groups or the illustrated group alone:

```sh
node research/dot/verify-residual17-w98-e1-e2-e5.js capD.txt
node research/dot/verify-residual17-w98-e1-e2-e5.js capD.txt 10,70,72
```
