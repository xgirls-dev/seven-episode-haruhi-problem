# C638: Twelve unmarked joins, three flat starting chains, fourth deficit three with loss at least four

Scope: total deficit 24, main-path loss nine, no marked connectors, no long penalty, no rotors, no extra incidence slots, and a class-disjoint main path of thirteen A-chains joined by twelve length-three corridors. Reversal lets us impose first deficit no greater than last deficit. This slice covers three flat starting chains (each deficit 0 and loss 0) and a fourth chain with deficit 3 and loss at least 4. Choices after the fourth chain are unrestricted within the scope.

[C265](../C265-unmarked-zero-deficit-start-corridors-1-7/STATEMENT.md) rules out first corridors 1 and 7 by forcing a repeat between the first two chains, independently of the number of later joins.

Use the same pinned full bank and exact remaining-budget check as [C456](../C456-unmarked-eleven-join-flat-first-corridors-3-4-flat-second/STATEMENT.md), with depth cap 12. The depth-cap argument 72 only sets the allowed number of joins. The physical budget stays 96, leaving 96 minus 6 times 12, or 24 ordinary rings. An exact path must therefore cover 600 of 720 classes, leaving 120 for the rings. For the union test, allowing every ordinary ring that intersects the path in at most one class is a relaxation, so failure of that test rules out a completion. The replay checks the 600-class cardinality and ring union in Python.

All four shards complete and produce no exact-budget masks at exactly twelve joins. The solver may emit shorter paths; the replay explicitly filters for twelve joins before testing coverage. [C637](../C637-unmarked-twelve-join-flat-first-second-0-loss-0-third-deficit-0-loss-0-fourth-deficit-4-loss-0-fifth-deficit-0-sixth-deficit-0-seventh-deficit-0/STATEMENT.md) and preceding certificates close fourth deficits 4 and higher. In the fourth-deficit-three slice, the full bank has no odd-deficit entries of loss below 2, so losses 2 and 3 remain. Fourth deficits 0–2 also remain open. The unrestricted range remains 5,901–5,905 plays.

Run `sha256sum -c SHA256SUMS && bash verify.sh` here from a full checkout with Bash, Node.js, Python 3 and a C++20 compiler.
