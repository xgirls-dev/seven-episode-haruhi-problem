# C574: Twelve unmarked joins, flat first chain, second deficit two with loss zero, first corridor six, positive third deficit

Scope: total deficit 24, main-path loss nine, no marked connectors, no long penalty, no rotors, no extra incidence slots, and a class-disjoint main path of thirteen A-chains joined by twelve length-three corridors. Reversal lets us impose first deficit no greater than last deficit. This slice covers a flat first chain and second-chain deficit 2 with loss 0 using first corridor 6 and positive third-chain deficit; choices after the third chain are unrestricted within the scope.

[C265](../C265-unmarked-zero-deficit-start-corridors-1-7/STATEMENT.md) rules out first corridors 1 and 7 by forcing a repeat between the first two chains, independently of the number of later joins. The replay keeps only corridor 6 at depth zero.

Use the same pinned full bank and exact remaining-budget check as [C456](../C456-unmarked-eleven-join-flat-first-corridors-3-4-flat-second/STATEMENT.md), with depth cap 12. The depth-cap argument 72 only sets the allowed number of joins. The physical budget stays 96, leaving 96 minus 6 times 12, or 24 ordinary rings. An exact path must therefore cover 600 of 720 classes, leaving 120 for the rings. For the union test, allowing every ordinary ring that intersects the path in at most one class is a relaxation, so failure of that test rules out a completion. The replay checks the 600-class cardinality and ring union in Python.

Each shard returns at the starting chain without a valid first join in corridors 2–5. The complete search therefore yields no class-disjoint exact-budget masks. With [C572](../C572-unmarked-twelve-join-flat-first-second-2-loss-0-corridor-0-third-deficit-0/STATEMENT.md) and C265, only first corridor 6 remains at second deficit 2/loss 0. Second deficits 0–1 are also open. The unrestricted range remains 5,901–5,905 plays.

Run `sha256sum -c SHA256SUMS && bash verify.sh` here from a full checkout with Bash, Node.js, Python 3 and a C++20 compiler.
