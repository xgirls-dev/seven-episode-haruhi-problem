# C341: First deficit 3 and loss 2, second deficit zero

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first chain has deficit 3 and loss 2; the second has deficit zero. All corridor choices, second-chain losses and subsequent chain budgets in this scope are included.

The replay uses the full bank, exact-count budget pruning and canonical class-disjoint enumeration from [C340](../C340-unmarked-eleven-join-first-3-loss-2-second-1-2/STATEMENT.md). The union of all four shards contains 60 distinct exact eleven-join class masks. With no extra incidence slots, each complementary ordinary ring can overlap the path in at most one class. For every mask, the path and all rings meeting this necessary condition still miss a required class. The Python check repeats the coverage test independently; it does not independently enumerate paths.

Together with C338 through C340 this rules out first deficit 3. Combined with C325 through C337, only first deficits 0–2 remain in this scoped unmarked eleven-join branch. The unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
