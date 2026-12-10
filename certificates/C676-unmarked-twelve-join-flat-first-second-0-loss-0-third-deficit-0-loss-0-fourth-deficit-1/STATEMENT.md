# C676: Twelve unmarked joins, three flat starting chains, fourth deficit one

Scope: total deficit 24, main-path loss nine, no marked connectors, no long penalty, no rotors, no extra incidence slots, and a class-disjoint main path of thirteen A-chains joined by twelve length-three corridors. Reversal lets us impose first deficit no greater than last deficit. This slice covers three flat starting chains (deficit 0 and loss 0) followed by a fourth chain with deficit 1. Fourth-chain loss and choices after the fourth chain are unrestricted within the scope.

[C265](../C265-unmarked-zero-deficit-start-corridors-1-7/STATEMENT.md) rules out first corridors 1 and 7 by forcing a repeat between the first two chains, independently of the number of later joins.

Use the same pinned full bank and exact remaining-budget check as [C456](../C456-unmarked-eleven-join-flat-first-corridors-3-4-flat-second/STATEMENT.md), with depth cap 12. The depth-cap argument 72 only sets the allowed number of joins. The physical budget stays 96, leaving 96 minus 6 times 12, or 24 ordinary rings. An exact path must therefore cover 600 of 720 classes, leaving 120 for the rings. For the union test, allowing every ordinary ring that intersects the path in at most one class is a relaxation, so failure of that test rules out a completion. The replay checks the 600-class cardinality and ring union in Python.

All four shards finish without an exact-budget path mask at exactly twelve joins. [C675](../C675-unmarked-twelve-join-flat-first-second-0-loss-0-third-deficit-0-loss-0-fourth-deficit-2-loss-0-fifth-deficit-0-loss-0-sixth-deficit-0-loss-0-seventh-deficit-0-loss-0-eighth-deficit-0-loss-0-ninth-flat/STATEMENT.md) closes fourth deficit 2; C621–C640 cover higher fourth deficits after three flat starting chains. Only fourth deficit 0 remains after three flat starting chains in this scope. The unrestricted range remains 5,901–5,905 plays.

Run `sha256sum -c SHA256SUMS && bash verify.sh` here from a full checkout with Bash, Node.js, Python 3 and a C++20 compiler.
