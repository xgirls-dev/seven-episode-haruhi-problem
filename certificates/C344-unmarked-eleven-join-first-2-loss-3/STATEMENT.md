# C344: First deficit 2, first loss 3

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first chain has deficit 2 and loss 3. All corridor choices, second-chain budgets and subsequent choices in this scope are included.

The replay uses the full bank, exact-count budget pruning and canonical class-disjoint enumeration from [C343](../C343-unmarked-eleven-join-first-2-loss-4/STATEMENT.md). The union of all four shards contains 77 distinct exact eleven-join class masks. With no extra incidence slots, each complementary ordinary ring can overlap the path in at most one class. For every mask, the path and all rings meeting this necessary condition still miss a required class. The Python check repeats the coverage test independently; it does not independently enumerate paths.

With C342 and C343, first losses 3–9 at first deficit 2 are ruled out. First losses 0–2 at first deficit 2 and first deficits 0–1 remain open in this branch. The unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
