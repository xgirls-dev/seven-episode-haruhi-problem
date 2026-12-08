# C348: First deficit 2 and loss 2, flat second chain

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first chain has deficit 2 and loss 2. The second has deficit and loss both zero. All corridor choices and subsequent chain budgets in this scope are included.

The replay uses the full bank, exact-count budget pruning and canonical class-disjoint enumeration from [C347](../C347-unmarked-eleven-join-first-2-loss-2-second-0-positive-loss/STATEMENT.md). The union of all four shards contains 51 distinct exact eleven-join class masks. With no extra incidence slots, each complementary ordinary ring can overlap the path in at most one class. For every mask, the path and all rings meeting this necessary condition miss a required class. The Python check repeats the coverage test independently; it does not independently enumerate paths.

Together with C345 through C347, this rules out first loss 2 at first deficit 2. With C342 through C344, only losses 0–1 remain at first deficit 2. First deficits 0–1 remain separate. The unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
