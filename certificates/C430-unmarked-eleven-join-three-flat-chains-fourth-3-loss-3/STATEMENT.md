# C430: Three flat chains, fourth deficit three and loss three

Scope: total deficit 24, no marked connectors, no long penalty, no rotors, and no extra incidence slots. The main path has loss nine, twelve A-chains, and exactly eleven length-three joins. The first three chains have deficit and loss zero. The fourth has deficit three and loss three. Later choices are unrestricted within this scope.

[C425](../C425-unmarked-eleven-join-flat-first-corridors-0-6-flat-second-third-0-loss-1/STATEMENT.md) and its predecessors reduce first corridors 0 and 6 to three flat chains. The replay independently rechecks the three-flat equivalence from [C305](../C305-flat-start-corridor-symmetry/STATEMENT.md). The only admissible first two corridor pairs are (0,0), (0,6), (6,0), and (6,6). Relabeling each third tail to `1234567` gives the same exact set of 90 visited classes, so all four pairs have equivalent continuation and ring coverage. The DFS uses only (0,0).

With the fourth deficit three and loss three, the complete search yields no class-disjoint exact-budget masks, so there is no path to complete with rings. Together with [C429](../C429-unmarked-eleven-join-three-flat-chains-fourth-3-loss-4-plus/STATEMENT.md), fourth deficit three now requires loss at most two; fourth deficits zero through two remain after three flat chains. Other first corridors are not addressed. The unrestricted range remains 5,901–5,905 plays.

Run `sha256sum -c SHA256SUMS && bash verify.sh` here from a full checkout with Bash, Node.js, Python 3 and a C++20 compiler.
