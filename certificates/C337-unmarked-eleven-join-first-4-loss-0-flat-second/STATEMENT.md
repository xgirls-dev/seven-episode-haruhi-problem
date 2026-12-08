# C337: First deficit 4 with zero loss and a flat second chain

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first chain has deficit 4 and loss zero. The second chain has deficit and loss both zero. All corridor choices and subsequent chain budgets in this scope are included.

The replay uses the full bank, exact-count budget pruning and canonical class-disjoint enumeration from [C336](../C336-unmarked-eleven-join-first-4-loss-0-second-0-positive-loss/STATEMENT.md). The union of all four shards contains 29 distinct exact eleven-join class masks. With no extra incidence slots, each complementary ordinary ring can overlap the path in at most one class. For every mask, the path and all rings meeting this necessary condition still miss a required class. The Python check repeats the coverage test independently; it does not independently enumerate paths.

This completes the first-deficit-4 case when combined with C328 through C336. With C325 through C327, first deficits 4–12 are all ruled out in this scoped unmarked eleven-join branch. Only initial deficits 0–3 remain in that branch. The unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
