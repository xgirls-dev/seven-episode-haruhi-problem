# C456: Flat first chain, first corridors 3 or 4, flat second chain

Scope: total deficit 24, no marked connectors, no long penalty, no rotors, and no extra incidence slots. The main path has loss nine, twelve A-chains, and exactly eleven length-three joins. The first chain has deficit and loss zero, forcing `55555`. Its outgoing corridor is 3 or 4 and the second chain has deficit and loss zero. Later choices are unrestricted within this scope.

The replay independently checks the first-corridor equivalence from [C305](../C305-flat-start-corridor-symmetry/STATEMENT.md): normalize the second-chain heads to `1234567`, then compare the complete sets of visited classes. The states for corridors 3 and 4 agree, preserving any continuation and ordinary-ring completion. The DFS uses corridor 3 only.

The verifier directly walks the two-flat prefix in both corridors. Both repeat a rotation class by the end of the second chain. The full-budget replay yields no class-disjoint exact-budget masks, so there is no path to complete with rings.

Together with [C455](../C455-unmarked-eleven-join-flat-first-corridors-3-4-second-0-positive-loss/STATEMENT.md) and its predecessors, this closes first corridors 3 and 4. [C439](../C439-unmarked-eleven-join-three-flat-chains-fourth-0-loss-1/STATEMENT.md), [C447](../C447-unmarked-eleven-join-flat-first-corridors-2-5-flat-second/STATEMENT.md), and [C265](../C265-unmarked-zero-deficit-start-corridors-1-7/STATEMENT.md) close all other corridors for a flat first chain. C325–C388 excluded all nonflat first chains, proving that eleven unmarked joins are impossible in this deficit-24 scope. The unrestricted range remains 5,901–5,905 plays.

Run `sha256sum -c SHA256SUMS && bash verify.sh` here from a full checkout with Bash, Node.js, Python 3 and a C++20 compiler.
