# C310: Fourth deficit 3 after three flat chains

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The open path has loss nine, eleven A-chains and exactly ten length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first three chains all have zero deficit and loss, and the fourth chain has deficit 3. Its loss, the third corridor, and every subsequent choice are unrestricted within the total budgets.

By [C305](../C305-flat-start-corridor-symmetry/STATEMENT.md), all four admissible three-flat prefixes share one continuation state up to relabeling, so the first and second corridors can both be taken as 0. The relabeling preserves later budgets, class-disjointness and ordinary-ring incidence. The replay uses the same full chain bank, canonical path search, budget pruning and cycle catalogue as [C304](../C304-unmarked-ten-join-flat-first-second-corridor-0-third-0-positive-loss/STATEMENT.md), with the new prefix filters. [C308](../C308-four-flat-chain-prefix-limit/STATEMENT.md) makes third corridors 0, 1, 2 and 3 sufficient for any fourth-chain word. Every omitted corridor yields a relabeled continuation of one of those four representatives.

The replay finds 37 distinct representative masks of 540 rotation classes each. A completion has a budget of 36 ordinary rings. Both the native and independent Python checkers show that, for every mask, even the union with all usable rings meeting the path in at most one class misses some required class. Thus no completion exists in this slice.

With [C306](../C306-unmarked-ten-join-three-flat-chains-fourth-10-24/STATEMENT.md), [C307](../C307-unmarked-ten-join-three-flat-chains-fourth-6-9/STATEMENT.md) and [C309](../C309-unmarked-ten-join-three-flat-chains-fourth-4-5/STATEMENT.md), this leaves only fourth deficits 0–2 after a three-flat prefix. This does not change the unrestricted bound.

Run `sha256sum -c SHA256SUMS && bash verify.sh` here from a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
