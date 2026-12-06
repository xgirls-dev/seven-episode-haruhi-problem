# C149: An unmarked eight-join exclusion, first corridors 0 and 6, second deficit 2–3

Scope: deficit $U=24$, no marked connectors ($q=B=0$), no long penalty ($W=0$), no rotors ($K=0$), and no extra incidence slots. The open path has loss nine, nine A-chains and exactly eight length-three joins. The first-chain deficit and loss are both 0. This certificate covers first corridors 0 and 6, numbered from zero in the pinned enumerator, **only when the second-chain deficit is from 2 through 3**. Later joins are unrestricted.

The complete census for corridor 0 in this band gives 23,364 distinct normalized masks, each with 480 required classes on the path. A completion needs 48 six-class ordinary rings. Native and independent bitset checks agree that no mask can reach all 720 classes even using the union of every ordinary ring that meets the mask in at most one class.

As in [C118](../C118-unmarked-seven-join-first-0-loss-0-corridors-06/STATEMENT.md), swapping symbols 5 and 6 preserves the starting set of 30 classes, exchanges target permutations 0 and 6, and preserves the ordinary-ring catalogue. Relabelling the continuation preserves all overlaps, losses, and deficits, including the restriction on the second deficit. The verifier checks the relevant transposition for this census.

[C144](../C144-unmarked-eight-join-first-0-loss-0-corridors-17/STATEMENT.md), [C145](../C145-unmarked-eight-join-first-0-loss-0-corridors-25/STATEMENT.md) and [C146](../C146-unmarked-eight-join-first-0-loss-0-corridors-34/STATEMENT.md) cover the other corridors at this starting shape. [C147](../C147-unmarked-eight-join-first-0-loss-0-corridors-06-second-8-24/STATEMENT.md) covers second deficits 8 through 24. [C148](../C148-unmarked-eight-join-first-0-loss-0-corridors-06-second-4-7/STATEMENT.md) covers second deficits 4 through 7. Corridors 0 and 6 with second deficit 0 or 1 and other join counts remain outside scope. The unrestricted lower bound is unchanged.

From a full checkout run `sha256sum -c SHA256SUMS && bash verify.sh` here. This requires Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`).
