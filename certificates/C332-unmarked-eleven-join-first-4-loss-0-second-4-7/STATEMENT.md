# C332: First deficit 4 with zero loss, second deficits 4–7

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first chain has deficit 4 and loss zero, and the second has deficit 4–7. Corridor choices and subsequent chain budgets are unrestricted within this scope.

The replay uses the full bank, exact-count budget pruning and canonical class-disjoint enumeration from [C331](../C331-unmarked-eleven-join-first-4-loss-0-second-8-20/STATEMENT.md). It extracts eight distinct exact eleven-join masks of 570 of 720 rotation classes. The ring budget is 30 ordinary rings. Both native and independent Python checks find that for every mask the path plus all rings that meet it at most once still miss a required class. No ring completion exists in this slice.

With C331 and earlier positive-loss exclusions, first deficit 4 now requires zero loss and second deficit at most 3 in the remaining unmarked eleven-join cases. First deficits 0–3 remain separate. The unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
