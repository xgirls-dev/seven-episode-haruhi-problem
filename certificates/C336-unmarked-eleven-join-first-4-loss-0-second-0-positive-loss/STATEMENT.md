# C336: First deficit 4 with zero loss, second deficit 0 with positive loss

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first chain has deficit 4 and loss zero. The second has deficit zero and strictly positive loss. All corridor choices and subsequent chain budgets in this scope are included.

The replay uses the full bank, exact-count budget pruning and canonical class-disjoint enumeration from [C335](../C335-unmarked-eleven-join-first-4-loss-0-second-1/STATEMENT.md). The union of all four shards contains one distinct exact eleven-join class mask. With no extra incidence slots, a complementary ordinary ring can overlap the path in at most one class. The path and all rings meeting this necessary condition still miss a required class. The Python check repeats the coverage test independently; it does not independently enumerate paths.

With C335 and its predecessors, the only remaining first-deficit-4 slice in this unmarked eleven-join branch has zero first loss, zero second deficit and zero second loss. First deficits 0–3 remain separate. The unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
