# C447: No second chain in first corridors 2 or 5

Scope: total deficit 24, no marked connectors, no long penalty, no rotors, and no extra incidence slots. The main path has loss nine, twelve A-chains, and exactly eleven length-three joins. The first chain has deficit and loss zero, forcing `55555`. Its outgoing corridor is 2 or 5. The second chain is also flat; C440–C446 account for the nonflat second chains.

The replay independently checks the first-corridor equivalence from [C305](../C305-flat-start-corridor-symmetry/STATEMENT.md). Normalizing the second-chain heads gives equal complete sets of visited classes for corridors 2 and 5, preserving every continuation. It also walks the two proposed flat prefixes directly and finds a repeated rotation class in both. Thus neither admits the flat second chain, regardless of the third chain or later choices. The full-budget replay for corridor 2 yields no class-disjoint exact-budget masks, so there is no path to complete with rings.

With [C446](../C446-unmarked-eleven-join-flat-first-corridors-2-5-second-0-positive-loss/STATEMENT.md) and its predecessors, corridors 2 and 5 are closed in this scope. With [C439](../C439-unmarked-eleven-join-three-flat-chains-fourth-0-loss-1/STATEMENT.md), [C265](../C265-unmarked-zero-deficit-start-corridors-1-7/STATEMENT.md), and C305, only first corridors 3 and 4 remain for the flat first chain. The unrestricted range remains 5,901–5,905 plays.

Run `sha256sum -c SHA256SUMS && bash verify.sh` here from a full checkout with Bash, Node.js, Python 3 and a C++20 compiler.
