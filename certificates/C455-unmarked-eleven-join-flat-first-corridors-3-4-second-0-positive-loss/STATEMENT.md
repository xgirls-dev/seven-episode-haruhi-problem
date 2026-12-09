# C455: Flat first chain, first corridors 3 or 4, second deficit zero and positive loss

Scope: total deficit 24, no marked connectors, no long penalty, no rotors, and no extra incidence slots. The main path has loss nine, twelve A-chains, and exactly eleven length-three joins. The first chain has deficit and loss zero, forcing `55555`. Its outgoing corridor is 3 or 4 and the second chain has deficit zero and positive loss. Later choices are unrestricted within this scope.

The replay independently checks the first-corridor equivalence from [C305](../C305-flat-start-corridor-symmetry/STATEMENT.md): normalize the second-chain heads to `1234567`, then compare the complete sets of visited classes. The states for corridors 3 and 4 agree, preserving any continuation and ordinary-ring completion. The DFS uses corridor 3 only.

The complete search yields 30 distinct exact-budget path masks. All fail ordinary-ring coverage, independently checked in Python. Together with [C454](../C454-unmarked-eleven-join-flat-first-corridors-3-4-second-1/STATEMENT.md), only a flat second chain remains for corridors 3 and 4. The unrestricted range remains 5,901–5,905 plays.

Run `sha256sum -c SHA256SUMS && bash verify.sh` here from a full checkout with Bash, Node.js, Python 3 and a C++20 compiler.
