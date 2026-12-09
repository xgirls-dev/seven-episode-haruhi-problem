# C540: Twelve unmarked joins, first deficit zero/loss one, flat second and third chains, fourth deficit at least four

Scope: total deficit 24, main-path loss nine, no marked connectors, no long penalty, no rotors, no extra incidence slots, and a class-disjoint main path of thirteen A-chains joined by twelve length-three corridors. Reversal lets us impose first deficit no greater than last deficit. This slice covers first deficit 0 with first-chain loss 1, flat second and third chains (deficit and loss zero), and fourth-chain deficit at least 4; choices after the fourth chain are unrestricted within the scope.

[C265](../C265-unmarked-zero-deficit-start-corridors-1-7/STATEMENT.md) rules out first corridors 1 and 7 by forcing a repeat between the first two chains, independently of the number of later joins. The replay skips those two corridors at depth zero.

Use the same pinned full bank and exact remaining-budget check as [C456](../C456-unmarked-eleven-join-flat-first-corridors-3-4-flat-second/STATEMENT.md), with depth cap 12. The depth-cap argument 72 only sets the allowed number of joins. The physical budget stays 96, leaving 96 minus 6 times 12, or 24 ordinary rings. An exact path must therefore cover 600 of 720 classes, leaving 120 for the rings. For the union test, allowing every ordinary ring that intersects the path in at most one class is a relaxation, so failure of that test rules out a completion. The replay checks the 600-class cardinality and ring union in Python if any exact masks occur.

The complete search yields 12 distinct exact-budget masks, all failing ordinary-ring coverage. The replay independently checks coverage in Python. Together with [C539](../C539-unmarked-twelve-join-first-0-loss-1-flat-second-third-0-positive-loss/STATEMENT.md), the remaining first-loss-one starts have flat second and third chains and fourth deficit at most 3. First loss 0 also remains. The unrestricted range remains 5,901–5,905 plays.

Run `sha256sum -c SHA256SUMS && bash verify.sh` here from a full checkout with Bash, Node.js, Python 3 and a C++20 compiler.
