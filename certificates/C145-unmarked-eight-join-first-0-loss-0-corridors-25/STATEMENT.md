# C145: An unmarked eight-join exclusion, first deficit and loss 0, first corridors 2 and 5

Scope: deficit $U=24$, no marked connectors ($q=B=0$), no long penalty ($W=0$), no rotors ($K=0$), and no extra incidence slots. The open path has loss nine, nine A-chains and exactly eight length-three joins. The first-chain deficit and loss are both 0. This certificate covers only first corridors 1 and 7, numbered from zero in the pinned enumerator. Later joins are unrestricted.

The scoped enumeration is empty for corridor 2. As in [C118](../C118-unmarked-seven-join-first-0-loss-0-corridors-06/STATEMENT.md), swapping symbols 5 and 6 preserves the initial path's set of covered classes, as well as the ordinary-ring catalogue. The verifier checks that this swap exchanges the first-corridor target permutations for 2 and 5. Relabelling all future permutations leaves their overlap moves, losses and deficits unchanged; thus any completion of corridor 5 would give one for corridor 2. The same argument applies here with eight joins.

[C143](../C143-unmarked-eight-join-first-0-loss-1/STATEMENT.md) and the preceding certificates eliminate the other first shapes in this eight-join family. [C144](../C144-unmarked-eight-join-first-0-loss-0-corridors-17/STATEMENT.md) excludes first corridors 1 and 7. At the zero-deficit, zero-loss start, first corridors 0, 3, 4 and 6 remain outside scope. The unrestricted lower bound is unchanged.

From a full checkout run `sha256sum -c SHA256SUMS && bash verify.sh` here. This requires Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`).
