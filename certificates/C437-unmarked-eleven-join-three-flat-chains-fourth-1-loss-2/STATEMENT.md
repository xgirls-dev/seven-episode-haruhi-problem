# C437: Three flat chains, fourth deficit one and loss two

Scope: total deficit 24, no marked connectors, no long penalty, no rotors, and no extra incidence slots. The main path has loss nine, twelve A-chains, and exactly eleven length-three joins. The first three chains have deficit and loss zero. The fourth has deficit one and loss two. Later choices are unrestricted within this scope.

[C425](../C425-unmarked-eleven-join-flat-first-corridors-0-6-flat-second-third-0-loss-1/STATEMENT.md) and its predecessors reduce first corridors 0 and 6 to three flat chains. The replay independently rechecks the three-flat equivalence from [C305](../C305-flat-start-corridor-symmetry/STATEMENT.md). The only admissible first two corridor pairs are (0,0), (0,6), (6,0), and (6,6). Relabeling each third tail to `1234567` gives the same exact set of 90 visited classes, so all four pairs have equivalent continuation and ring coverage. The DFS uses only (0,0).

With the fourth deficit one and loss two, the complete search yields no class-disjoint exact-budget masks, so there is no path to complete with rings. With [C436](../C436-unmarked-eleven-join-three-flat-chains-fourth-1-loss-3-plus/STATEMENT.md), fourth deficit one now requires loss at most one. Fourth deficit zero remains open at positive loss; [C315](../C315-no-exit-after-four-flat-chains/STATEMENT.md) rules out the fourth flat chain. Other first corridors are not addressed. The unrestricted range remains 5,901–5,905 plays.

Run `sha256sum -c SHA256SUMS && bash verify.sh` here from a full checkout with Bash, Node.js, Python 3 and a C++20 compiler.
