# C516: Twelve unmarked joins, canonical first deficit one/loss two, flat second and third chains

Scope: total deficit 24, main-path loss nine, no marked connectors, no long penalty, no rotors, no extra incidence slots, and a class-disjoint main path of thirteen A-chains joined by twelve length-three corridors. Reversal lets us impose first deficit no greater than last deficit. This slice covers canonical first deficit 1 with first-chain loss 2 and zero deficit and loss on each of the second and third chains; later choices are unrestricted within the scope.

Use the same pinned full bank and exact remaining-budget check as [C456](../C456-unmarked-eleven-join-flat-first-corridors-3-4-flat-second/STATEMENT.md), with depth cap 12. The depth-cap argument 72 only sets the allowed number of joins. The physical budget stays 96, leaving 96 minus 6 times 12, or 24 ordinary rings. An exact path must therefore cover 600 of 720 classes, leaving 120 for the rings. For the union test, allowing every ordinary ring that intersects the path in at most one class is a relaxation, so failure of that test rules out a completion. The replay checks the 600-class cardinality and ring union in Python if any exact masks occur.

The complete search yields 8 distinct exact-budget masks, all failing ordinary-ring coverage. Python independently checks coverage. Together with [C515](../C515-unmarked-twelve-join-first-1-loss-2-flat-second-third-0-positive-loss/STATEMENT.md) and its predecessors, this closes canonical first deficit 1. Only first deficit zero remains. The unrestricted range remains 5,901–5,905 plays.

Run `sha256sum -c SHA256SUMS && bash verify.sh` here from a full checkout with Bash, Node.js, Python 3 and a C++20 compiler.
