# C333: First deficit 4 with zero loss, second deficit 3

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first chain has deficit 4 and loss zero, and the second has deficit 3. Corridor choices and subsequent chain budgets are unrestricted within this scope.

The replay uses the full bank, exact-count budget pruning and canonical class-disjoint enumeration from [C332](../C332-unmarked-eleven-join-first-4-loss-0-second-4-7/STATEMENT.md). The complete union of four path shards contains no exact eleven-join mask. Shorter profiles do not count; a ring-completion argument is unnecessary.

With C332 and its predecessors, first deficit 4 now requires zero loss and second deficit at most 2 in the remaining unmarked eleven-join cases. First deficits 0–3 remain separate. The unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
