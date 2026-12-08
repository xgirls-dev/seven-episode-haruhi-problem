# C335: First deficit 4 with zero loss, second deficit 1

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first chain has deficit 4 and loss zero, and the second has deficit 1. All corridor choices, second-chain losses and subsequent chain budgets in this scope are included.

The replay uses the full bank, exact-count budget pruning and canonical class-disjoint enumeration from [C334](../C334-unmarked-eleven-join-first-4-loss-0-second-2/STATEMENT.md). The union of all four shards has no exact eleven-join mask. Shorter profiles do not count, so no ring-completion argument is needed.

With C334 and its predecessors, first deficit 4 now requires both zero first loss and zero second deficit in the remaining unmarked eleven-join cases. First deficits 0–3 remain separate. The unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
