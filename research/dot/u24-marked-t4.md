# Deficit 24 at 5,904 plays: positive long-transition penalty excluded

This closes the marked $W>0$ branch at $U=24$. The unmarked $W>0$ branch was [already excluded](https://github.com/xgirls-dev/seven-episode-haruhi-problem/commit/521baadb9ca11a45d963f13483302933236ef91d). Thus at most 5,904 plays and deficit 24 require $W=0$. This does not rule out the $W=0$ cases or higher deficits.

## Reduction to the existing marked cores

At exactly 5,904 plays, the relevant new case is $R=858$; lower (R) was covered in the [marked short check](verify-u24-marked-short.sh). The repeat-cut ledger has base 48 and excess budget 9. All component excesses are nonnegative, including the whole-deficit special component by the previous charge-52 exclusion. The first positive long-transition penalty is 5 for one T4. A second T4 or a longer corridor exceeds the budget. After this single T4 is paid, at most four units remain.

Apply the short marked argument to those four units. There is exactly one even surviving special core of deficit at most 20; the deficit-22 and deficit-24 cores and nonrotors cannot fit. All cuts are accounted for. A mixed cycle containing a T4 could not supply the cycle credit $J$ and its missed-cut penalty cannot fit. The only potential $P=1$ or $X=1$ cases require core excess three and no other expenditure. The same literal closure and singleton-overlap tests as in the short check eliminate them: a T4 does not change a seam internal to the special core or supply the repeat cut being tested.

The 254 physical core bodies are therefore unchanged. The remaining T4 is on an exterior wing. Each wing is a sequence of A-chains joined by T3s or by the unique T4 (including the transition next to the core). Across the wings the deficit sum is $24-d_{core}$, and the wing losses plus rotor count are $4-δ_{core}$. The scan keeps all 44 normalized T4 targets, requires exactly one across the two wings, and rejects a mask overlap. Reversal exchanges the wings and preserves the core catalogue and the T4 catalogue (the latter has 30 reversal orbits, including 16 fixed targets). Hence the same left-loss at most right-loss condition as in the short check is valid.

## Replay

First produce `short-wings.tsv` and `bodies24.tsv` with the [marked short replay](verify-u24-marked-short.sh), using its documented banks. With both files in the working directory and `SRC` set to this source directory:

```sh
g++ -O3 -std=c++20 "$SRC/verify-u24-marked-t4-wings.cpp" -o wingsT4
./wingsT4 short-wings.tsv bodies24.tsv 0 > control.support 2> control.log
./wingsT4 short-wings.tsv bodies24.tsv 1 > t4.support 2> t4.log
grep -Fx 'X 0 tests 129544 physical 6 by rotor 6 0 0 0 0' control.log
grep -Fx 'X 0 tests 4059244 physical 156 by rotor 150 6 0 0 0' t4.log
grep -Fx 'distinct 127 6 0 0 0' t4.log
grep -Fx 'supported 0 0 0 0 0' t4.log
test ! -s control.support && test ! -s t4.support
```

The no-T4 control reproduced all six physical marked short masks. With the T4 there were 4,059,244 budget-compatible meets and 156 physical ones (150 without rotors, six with one). These gave 127 distinct no-rotor masks and six distinct one-rotor masks. Every one missed at least one class even after enlarging coverage by the union of all individually eligible rings and, when permitted, rotors. Exact joint completion is therefore impossible in this branch.
