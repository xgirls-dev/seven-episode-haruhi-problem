# C351: First deficit 2 and loss 1, second deficit zero with positive loss

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first chain has deficit 2 and loss 1. The second has deficit zero and strictly positive loss. All corridor choices and subsequent chain budgets in this scope are included.

The replay uses the full bank, exact-count budget pruning and canonical class-disjoint enumeration from [C350](../C350-unmarked-eleven-join-first-2-loss-1-second-1-2/STATEMENT.md). The union of all four shards contains four distinct exact eleven-join class masks. With no extra incidence slots, each complementary ordinary ring can overlap the path in at most one class. For every mask, the path and all rings meeting this necessary condition miss a required class. The Python check independently repeats the coverage test, not the path enumeration.

Together with C349 and C350, this leaves only zero second deficit and zero second loss at first deficit 2 and first loss 1. First deficit 2 with loss 0 and first deficits 0–1 remain separate. The unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
