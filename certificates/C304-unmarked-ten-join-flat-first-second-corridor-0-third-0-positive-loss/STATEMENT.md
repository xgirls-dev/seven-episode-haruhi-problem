# C304: Third deficit zero and positive loss after two flat chains

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The open path has loss nine, eleven A-chains and exactly ten length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first and second chains have zero deficit and zero loss, the first corridor is 0 in normalized labels, and the third chain has zero deficit and positive loss. Its positive loss can be any value from 1 to 4 in the verified chain bank. The second corridor and all subsequent choices are unrestricted within the total budgets.

This replay retains the full chain bank, canonical class-disjoint path search, exact-count budget pruning and cycle catalogue from [C303](../C303-unmarked-ten-join-flat-first-second-corridor-0-third-1/STATEMENT.md). Only the third-chain slice changes, now requiring zero deficit and positive loss.

The replay finds 152 distinct masks, each covering 540 of the 720 rotation classes. The completion budget is 36 ordinary rings. Both native and independent Python coverage checks find that, for every mask, the union of the path and all ordinary rings meeting it in at most one class leaves a class uncovered. Thus no completion exists in this slice.

[C278](../C278-flat-prefix-continuation-equivalence/STATEMENT.md) transfers this result to first corridor 6 with two flat initial chains by a relabeling of the full prefix state. Together with C303 and its predecessors, only a third chain with zero deficit and loss remains at these two initial prefixes in the unmarked ten-join scope. The unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` here from a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
