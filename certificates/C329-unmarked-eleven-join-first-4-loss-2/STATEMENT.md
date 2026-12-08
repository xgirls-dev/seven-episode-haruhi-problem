# C329: First deficit 4 and first loss 2 in the unmarked eleven-join branch

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. Orient by reversal so the first chain's deficit is at most the last's. This slice allows every first chain of deficit 4 and loss two. All subsequent choices are unrestricted within the total budgets.

The replay uses the full bank, exact-count budget pruning and canonical class-disjoint search from [C327](../C327-unmarked-eleven-join-first-5/STATEMENT.md). It extracts 225 distinct exact depth-eleven masks, covering 570 of 720 rotation classes each. The completion budget is 30 ordinary rings. For every mask, both native and independent Python checks find that even the union with all ordinary rings meeting the path in at most one class misses a required class. Thus no scoped completion exists.

After [C328](../C328-unmarked-eleven-join-first-4-loss-3-9/STATEMENT.md) and this exclusion, initial deficits 0–3 and initial deficit 4 with losses 0–1 remain in this branch. The unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
