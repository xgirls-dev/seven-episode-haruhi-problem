# C349: First deficit 2 and loss 1, second deficit at least 3

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first chain has deficit 2 and loss 1. The second has deficit at least 3. All corridor choices, second-chain losses and subsequent chain budgets in this scope are included.

The replay uses the full bank, exact-count budget pruning and canonical class-disjoint enumeration from [C348](../C348-unmarked-eleven-join-first-2-loss-2-flat-second/STATEMENT.md). The union of all four shards contains 67 distinct exact eleven-join class masks. With no extra incidence slots, each complementary ordinary ring can overlap the path in at most one class. For every mask, the path and all rings meeting this necessary condition miss a required class. The Python check independently repeats the coverage test, not the path enumeration.

At first deficit 2 and loss 1, second deficits 0–2 remain. First deficit 2 with loss 0 and first deficits 0–1 remain separate. The unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
