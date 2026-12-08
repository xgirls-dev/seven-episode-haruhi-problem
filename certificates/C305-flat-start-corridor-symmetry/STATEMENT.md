# C305: Exact corridor symmetries after a flat first chain

Consider a class-injective path of A-chains with length-three corridors and an initial chain with deficit and loss both zero. The only such chain word is `55555`. Normalize its first permutation to `1234567` by a global relabeling. Write $S$ for its 30 visited rotation classes and $h_k$ for the full seven-symbol head permutation at the far end of corridor $k$, before taking any steps in the second chain.

For each $k$, rename the symbols in $h_k$, in order, to `1234567` and apply this renaming to $S$. The two independent checks find exactly these equality classes of renamed sets:

| First corridor representatives | Equivalent choices |
| --- | --- |
| 0 | 0, 6 |
| 1 | 1, 7 |
| 2 | 2, 5 |
| 3 | 3, 4 |

This compares complete sets, not cardinalities. Equal normalized sets mean that a global relabeling maps one state's 30 visited classes and next head to the other's. Both have spent the same budgets. All further chain and corridor moves commute with relabeling, and visiting a class from the first chain is forbidden in both states. The correspondence therefore works for **any** second-chain word and any continuation; ordinary-ring incidence and coverage are preserved too. This strengthens the flat-second-chain comparison in [C278](../C278-flat-prefix-continuation-equivalence/STATEMENT.md). It does not assert the same equivalence at first loss one.

The independent checks also enumerate the three-flat-chain prefixes. As in [C273](../C273-flat-prefix-corridors/STATEMENT.md), the only admissible pairs of corridors are $(0,0),(0,6),(6,0),(6,6)$. The four 90-class sets become literally equal after normalizing their full tails to `1234567`. Since their spent budgets agree, all four have equivalent continuations, preserving subsequent deficits, losses and join counts.

For the unmarked, no-extra-incidence, zero-long-penalty, zero-rotor ten-join case at deficit 24, [C265](../C265-unmarked-zero-deficit-start-corridors-1-7/STATEMENT.md) excludes corridors 1 and 7 at a flat first chain. It is now enough to consider representatives 0, 2 and 3, not all six remaining first corridors. In representative 0, C280 through [C304](../C304-unmarked-ten-join-flat-first-second-corridor-0-third-0-positive-loss/STATEMENT.md) leave just the three-flat-chain prefix, which can be checked using corridor pair $(0,0)$ alone. This is a reduction, not an exclusion of the three-flat-chain case or a change to the unrestricted bound.

Run `sha256sum -c SHA256SUMS && bash verify.sh` here from a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
