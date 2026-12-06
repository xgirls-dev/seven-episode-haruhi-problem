# C158: An unmarked eight-join exclusion, first corridors 0 and 6, first two chains at deficit and loss 0, third deficit 0, third loss 2–4

Scope: deficit $U=24$, no marked connectors ($q=B=0$), no long penalty ($W=0$), no rotors ($K=0$), and no extra incidence slots. The open path has loss nine, nine A-chains and exactly eight length-three joins. The first two chains both have deficit and loss 0. First corridors 0 and 6 are numbered from zero in the pinned enumerator; the third chain has deficit 0 and loss 2 through 4. Apart from these conditions the joins are unrestricted.

The census for corridor 0 gives 692 distinct normalized masks, each with 480 classes. A completion needs 48 ordinary rings of six classes each. Both the native and independent bitset checks show that no path mask covers all 720 classes even when augmented by every ordinary ring meeting the mask in at most one class.

The checked swap of symbols 5 and 6 preserves the initial set of classes and ordinary rings and exchanges the first-corridor target permutations. Relabelling preserves the deficits and losses of subsequent chains. As in [C147](../C147-unmarked-eight-join-first-0-loss-0-corridors-06-second-8-24/STATEMENT.md), the exclusion transfers to corridor 6.

[C153](../C153-unmarked-eight-join-first-0-loss-0-corridors-06-second-0-loss-1/STATEMENT.md) and its cited predecessors cover the other first and second chains in this eight-join family. [C154](../C154-unmarked-eight-join-corridors-06-second-flat-third-8-24/STATEMENT.md) covers third deficits 8 through 24. [C155](../C155-unmarked-eight-join-corridors-06-second-flat-third-4-7/STATEMENT.md) covers third deficits 4 through 7. [C156](../C156-unmarked-eight-join-corridors-06-second-flat-third-2-3/STATEMENT.md) covers third deficits 2 and 3. [C157](../C157-unmarked-eight-join-corridors-06-second-flat-third-1/STATEMENT.md) covers third deficit 1. The remaining third deficit 0 with third loss 0 or 1 and other join counts are outside scope. The unrestricted lower bound is unchanged.

From a full checkout run `sha256sum -c SHA256SUMS && bash verify.sh` here. This requires Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`).
