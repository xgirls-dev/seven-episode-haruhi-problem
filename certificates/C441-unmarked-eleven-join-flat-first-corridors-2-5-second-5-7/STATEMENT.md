# C441: Flat first chain, first corridors 2 or 5, second deficit five through seven

Scope: total deficit 24, no marked connectors, no long penalty, no rotors, and no extra incidence slots. The main path has loss nine, twelve A-chains, and exactly eleven length-three joins. The first chain has deficit and loss zero, forcing `55555`. Its outgoing corridor is 2 or 5 and the second chain has deficit five through seven. Its loss and later choices are unrestricted within this scope.

The replay independently checks the first-corridor equivalence from [C305](../C305-flat-start-corridor-symmetry/STATEMENT.md): normalize the second-chain heads to `1234567`, then compare the complete sets of visited classes. The states for corridors 2 and 5 agree, preserving any continuation and ordinary-ring completion. The DFS uses corridor 2 only.

The complete search yields no class-disjoint exact-budget masks, so there is no path to complete with rings. Together with [C440](../C440-unmarked-eleven-join-flat-first-corridors-2-5-second-8-plus/STATEMENT.md), only second deficits zero through four remain for corridors 2 and 5. Other first corridors are not addressed. The unrestricted range remains 5,901–5,905 plays.

Run `sha256sum -c SHA256SUMS && bash verify.sh` here from a full checkout with Bash, Node.js, Python 3 and a C++20 compiler.
