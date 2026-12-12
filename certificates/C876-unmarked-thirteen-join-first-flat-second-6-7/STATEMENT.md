# C876: Thirteen unmarked joins, flat first chain, second deficits six and seven

Scope: total deficit 24, main-path loss nine, no marked connectors, no long penalty, no rotors, no extra incidence slots, and a class-disjoint main path of fourteen A-chains joined by thirteen length-three corridors. Reversal puts the lesser endpoint deficit first, so the canonical first deficit is at most 12. This certificate covers canonical first deficit 0 with first loss 0 and second deficit 6 or 7, without additional restrictions on later chains.

Use the same pinned full bank as C457 and the same exact remaining-budget enumeration, now at depth 13. The depth-cap argument 78 does not change the physical budget 96. Thirteen joins use 78 of those units, leaving 18 ordinary rings. Each ring contributes at most five classes outside the path because it must intersect it. In this exact deficit/loss slice the path mask has 630 classes; the independent checker verifies this for every emitted mask. Union coverage lets every ring intersecting the mask in at most one class contribute, which is a relaxation.

The completed enumeration and ordinary-ring checks exclude this slice. [C874](../C874-unmarked-thirteen-join-first-0-loss-1-second-through-fifth-flat/STATEMENT.md) closes first loss 1 at first deficit 0 and links to earlier exclusions. [C875](../C875-unmarked-thirteen-join-first-flat-second-8-plus/STATEMENT.md) excludes second deficit at least 8 after a flat first chain. Second deficits 0–5 remain. The unrestricted range remains 5,901–5,905 plays.

From this directory in a full checkout, run `sha256sum -c SHA256SUMS && bash verify.sh` with Bash, Node.js, Python 3 and a C++20 compiler.
