# C316: No unmarked ten-join path starts flat through corridor 2

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The open path has loss nine, eleven A-chains and exactly ten length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first chain has zero deficit and loss, the first corridor is 2, and every other chain and corridor choice is unrestricted within the total budgets.

The replay regenerates the full direct and split chain bank through deficit 24, with its agreement check at 19. Nonnegative budgets bound each chain separately, and an odd-deficit chain has loss at least two, so the even total deficit permits no odd individual deficit at loss above seven. The replay uses the canonical class-disjoint path search and exact-count budget test from [C314](../C314-unmarked-ten-join-three-flat-chains-fourth-0-positive-loss/STATEMENT.md), restricting only the initial flat word and corridor 2.

A separate check of the second chain using the JavaScript path catalogue finds 33 bank words with no class overlap or repetition at that point. These have deficit between 3 and 12 and loss at least six. This small census is independently verified only as a check on the first transition; the native search does not use a hardcoded word list. Four exhaustive native shards yield **no exact ten-join path masks**, so no ring-completion argument is needed.

By [C305](../C305-flat-start-corridor-symmetry/STATEMENT.md) the full entry state of corridor 5 is the same as corridor 2 up to relabeling. The exclusion therefore covers both. With [C315](../C315-no-exit-after-four-flat-chains/STATEMENT.md) and its predecessors, only first corridor 3, representing 3 and 4, remains in this unmarked ten-join scope with a flat start. The unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
