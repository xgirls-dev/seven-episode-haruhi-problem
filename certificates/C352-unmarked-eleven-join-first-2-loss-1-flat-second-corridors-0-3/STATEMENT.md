# C352: First deficit 2 and loss 1, flat second chain, first corridors 0–3

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first chain has deficit 2 and loss 1, and the second has zero deficit and loss. The first corridor uses an index from 0 through 3 in the pinned enumerator's zero-based ordering; all subsequent corridor choices and chain budgets in this scope are included.

The replay uses the full bank, exact-count budget pruning and canonical class-disjoint enumeration from [C351](../C351-unmarked-eleven-join-first-2-loss-1-second-0-positive-loss/STATEMENT.md). The union of all four shards contains 181 distinct exact eleven-join class masks. With no extra incidence slots, each complementary ordinary ring can overlap the path in at most one class. For every mask, the path and all rings meeting this necessary condition miss a required class. The Python check independently repeats the coverage test, not the path enumeration.

For first deficit 2 and first loss 1, only a flat second chain with first corridor 4–7 remains. First deficit 2 with loss 0 and first deficits 0–1 remain separate. The unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
