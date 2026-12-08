# C346: First deficit 2 and loss 2, second deficit 1

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first chain has deficit 2 and loss 2, and the second has deficit 1. All corridor choices, second-chain losses and subsequent chain budgets in this scope are included.

The replay uses the full bank, exact-count budget pruning and canonical class-disjoint enumeration from [C345](../C345-unmarked-eleven-join-first-2-loss-2-second-2-plus/STATEMENT.md). The union of all four shards contains no exact eleven-join class mask. Shorter profiles do not count, so no ring-completion argument is needed.

At first deficit 2 and loss 2, only second deficit zero remains in this branch. First deficit 2 with loss 0–1 and first deficits 0–1 remain separate. The unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
