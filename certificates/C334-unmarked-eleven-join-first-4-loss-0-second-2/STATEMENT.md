# C334: First deficit 4 with zero loss, second deficit 2

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first chain has deficit 4 and loss zero, and the second has deficit 2. Corridor choices, second-chain loss and subsequent chain budgets are unrestricted within this scope.

The replay uses the full bank, exact-count budget pruning and canonical class-disjoint enumeration from [C333](../C333-unmarked-eleven-join-first-4-loss-0-second-3/STATEMENT.md). The union of the four shards contains 23 distinct exact eleven-join class masks. With no extra incidence slots, each complementary ordinary ring can overlap a path mask in at most one class. For every mask, the union of the path and all rings meeting this necessary condition misses at least one required class. The Python check independently repeats the coverage test; it does not independently enumerate the paths.

Combining this slice with C333 and its predecessors, first deficit 4 now requires zero loss and second deficit 0 or 1 in the remaining unmarked eleven-join cases. First deficits 0–3 remain separate. The unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
