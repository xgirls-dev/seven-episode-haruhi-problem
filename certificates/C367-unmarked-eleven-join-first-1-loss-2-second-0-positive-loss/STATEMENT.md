# C367: First deficit 1 and loss 2, second deficit zero with positive loss

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first chain has deficit 1 and loss 2; the second has deficit zero and strictly positive loss. All corridor choices and later budgets in this scope are included.

The replay uses the full chain bank, exact-count pruning and class-disjoint enumeration from [C366](../C366-unmarked-eleven-join-first-1-loss-2-second-1-2/STATEMENT.md). The union of all four shards contains 40 distinct exact eleven-join class masks. With no extra incidence slots, each complementary ordinary ring can overlap the path in at most one class. For every mask, the path and all rings meeting that condition miss a required class. The Python checker independently repeats the ring coverage check, not the path enumeration.

At first deficit 1 and loss 2, only a second chain with zero deficit and zero loss remains in this branch. First deficit zero remains open. The unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
