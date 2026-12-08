# C331: First deficit 4 with zero loss, second deficits 8–20

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first chain has deficit 4 and loss zero. This slice covers all second-chain deficits at least 8 (bounded above by 20 by the total deficit, before the last-chain constraint), and all losses and corridor choices consistent with the total budgets.

The replay uses the full direct and split bank, exact-count budget pruning and canonical class-disjoint search of [C330](../C330-unmarked-eleven-join-first-4-loss-1/STATEMENT.md), with the initial and second-deficit predicates specified above. Four exhaustive shards emit no exact eleven-join paths. The ordinary-ring check receives an empty set, so ring completion is not needed for the exclusion.

After the positive-loss exclusions and this result, first deficit 4 requires zero loss and second deficit at most 7 in the remaining unmarked eleven-join cases. First deficits 0–3 remain separate. The unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
