# C340: First deficit 3 and loss 2, second deficits 1–2

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first chain has deficit 3 and loss 2; the second has deficit 1 or 2. Corridor choices, second-chain loss and subsequent chain budgets are unrestricted within this scope.

The replay uses the full bank, exact-count budget pruning and canonical class-disjoint enumeration from [C339](../C339-unmarked-eleven-join-first-3-loss-2-second-3-plus/STATEMENT.md). The union of all four shards contains 27 distinct exact eleven-join class masks. With no extra incidence slots, each complementary ordinary ring can overlap the path in at most one class. For each mask, the path and all rings meeting this necessary condition still miss a required class. The Python check repeats the coverage test independently; it does not independently enumerate paths.

With C338 and C339, first deficit 3 now requires first loss 2 and second deficit zero in this branch. First deficits 0–2 remain separate. The unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
