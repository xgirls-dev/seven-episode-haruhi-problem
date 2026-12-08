# C347: First deficit 2 and loss 2, second deficit zero with positive loss

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first chain has deficit 2 and loss 2. The second has deficit zero and strictly positive loss. All corridor choices and subsequent chain budgets in this scope are included.

The replay uses the full bank, exact-count budget pruning and canonical class-disjoint enumeration from [C346](../C346-unmarked-eleven-join-first-2-loss-2-second-1/STATEMENT.md). The union of all four shards contains five distinct exact eleven-join class masks. With no extra incidence slots, each complementary ordinary ring can overlap the path in at most one class. For each mask, the path and all rings meeting this necessary condition still miss a required class. The Python check repeats the coverage test independently; it does not independently enumerate paths.

At first deficit 2 and first loss 2, only zero second deficit and zero second loss remain in this branch. First deficit 2 with loss 0–1 and first deficits 0–1 remain separate. The unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
