# C327: First deficit 5 in the unmarked eleven-join branch

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. Orient by reversal so the first chain's deficit is at most the last's. This slice allows every start with deficit 5 and all continuations within the total budgets.

The replay uses the full bank, exact-count budget pruning and canonical class-disjoint search from [C325](../C325-unmarked-eleven-join-first-8-12/STATEMENT.md). From four exhaustive shards it extracts 16 distinct exact depth-eleven path masks, each covering 570 of the 720 rotation classes. The completion budget is 30 ordinary rings. For every path mask, both native and independent Python checks verify that the path together with all ordinary rings meeting it in at most one class still misses some class. Thus no completion exists in this slice.

With [C326](../C326-unmarked-eleven-join-first-6-7/STATEMENT.md) and C325 this leaves only first deficits 0–4 in the unmarked eleven-join scope. The unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
