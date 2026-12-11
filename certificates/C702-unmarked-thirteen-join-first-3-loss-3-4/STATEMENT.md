# C702: Thirteen unmarked joins, first deficit three with loss three or four

Scope: total deficit 24, main-path loss nine, no marked connectors, no long penalty, no rotors, no extra incidence slots, and a class-disjoint main path of fourteen A-chains joined by thirteen length-three corridors. Reversal puts the lesser endpoint deficit first, so the canonical first deficit is at most 12. This certificate covers first deficit 3 at losses 3 and 4, without further restrictions after the first chain.

Use the same pinned full bank as C457 and the same exact remaining-budget enumeration, now at depth 13. The depth-cap argument 78 does not change the physical budget 96. Thirteen joins use 78 of those units, leaving 18 ordinary rings. Each ring contributes at most five classes outside the path because it must intersect it. In this exact deficit/loss slice the path mask has 630 classes; the independent checker verifies this for every emitted mask. Union coverage lets every ring intersecting the mask in at most one class contribute, which is a relaxation.

All four shards finish with no class-disjoint exact-budget mask at exactly thirteen joins. [C700](../C700-unmarked-thirteen-join-first-4-loss-0-second-flat/STATEMENT.md) and its predecessors exclude first deficit 4 or higher in this scope. [C701](../C701-unmarked-thirteen-join-first-3-loss-5-plus/STATEMENT.md) excludes first deficit 3 at loss 5 and higher. At first deficit 3, only loss 2 remains: the pinned bank has no odd-deficit chain with loss below 2. First deficits 0–2 remain open. The unrestricted range is still 5,901–5,905 plays.

From this directory in a full checkout, run `sha256sum -c SHA256SUMS && bash verify.sh` with Bash, Node.js, Python 3 and a C++20 compiler.
