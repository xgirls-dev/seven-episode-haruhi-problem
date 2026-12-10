# C630: Twelve unmarked joins, three flat starting chains, fourth deficit four with loss zero, fifth deficit zero, sixth deficit at least four

Scope: total deficit 24, main-path loss nine, no marked connectors, no long penalty, no rotors, no extra incidence slots, and a class-disjoint main path of thirteen A-chains joined by twelve length-three corridors. Reversal lets us impose first deficit no greater than last deficit. This slice covers three flat starting chains (each deficit 0 and loss 0) and a fourth chain with deficit 4 and loss 0 and a fifth chain with deficit 0 and a sixth chain with deficit at least 4, using any first corridor. Choices after the sixth chain are unrestricted within the scope.

[C265](../C265-unmarked-zero-deficit-start-corridors-1-7/STATEMENT.md) rules out first corridors 1 and 7 by forcing a repeat between the first two chains, independently of the number of later joins.

Use the same pinned full bank and exact remaining-budget check as [C456](../C456-unmarked-eleven-join-flat-first-corridors-3-4-flat-second/STATEMENT.md), with depth cap 12. The depth-cap argument 72 only sets the allowed number of joins. The physical budget stays 96, leaving 96 minus 6 times 12, or 24 ordinary rings. An exact path must therefore cover 600 of 720 classes, leaving 120 for the rings. For the union test, allowing every ordinary ring that intersects the path in at most one class is a relaxation, so failure of that test rules out a completion. The replay checks the 600-class cardinality and ring union in Python.

The complete search yields 4 distinct exact-budget masks, with no survivors of ordinary-ring coverage in either implementation. [C629](../C629-unmarked-twelve-join-flat-first-second-0-loss-0-third-deficit-0-loss-0-fourth-deficit-4-loss-0-fifth-deficit-1/STATEMENT.md) and earlier certificates exclude every positive fifth deficit at fourth deficit 4 and loss 0. In the fifth-deficit-zero slice, sixth deficits 0–3 remain open. Fourth deficits 0–3 also remain open. The unrestricted range remains 5,901–5,905 plays.

Run `sha256sum -c SHA256SUMS && bash verify.sh` here from a full checkout with Bash, Node.js, Python 3 and a C++20 compiler.
