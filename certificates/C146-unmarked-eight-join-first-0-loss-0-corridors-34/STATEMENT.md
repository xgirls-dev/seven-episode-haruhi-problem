# C146: An unmarked eight-join exclusion, first deficit and loss 0, first corridors 3 and 4

Scope: deficit $U=24$, no marked connectors ($q=B=0$), no long penalty ($W=0$), no rotors ($K=0$), and no extra incidence slots. The open path has loss nine, nine A-chains and exactly eight length-three joins. The first-chain deficit and loss are both 0. This certificate covers first corridors 3 and 4, numbered from zero in the pinned enumerator. Later joins are unrestricted.

The complete census for corridor 3 gives 6,960 distinct normalized masks, each with 480 required classes on the path. A completion needs 48 six-class ordinary rings. Native and independent bitset checks agree that no mask can reach all 720 classes even using the union of every ordinary ring that meets the mask in at most one class.

As in [C145](../C145-unmarked-eight-join-first-0-loss-0-corridors-25/STATEMENT.md), swapping symbols 5 and 6 preserves the starting set of 30 classes and the ordinary-ring catalogue. Here the checker confirms it exchanges target permutations 3 and 4. Relabelling the continuation preserves all overlaps, losses, and deficits, so the same exclusion holds for corridor 4.

[C144](../C144-unmarked-eight-join-first-0-loss-0-corridors-17/STATEMENT.md) and C145 cover corridors 1, 7, 2 and 5 respectively. Corridors 0 and 6 and other join counts remain outside scope. The unrestricted lower bound is unchanged.

From a full checkout run `sha256sum -c SHA256SUMS && bash verify.sh` here. This requires Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`).
