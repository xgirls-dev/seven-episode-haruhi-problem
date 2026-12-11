# C815: Thirteen unmarked joins, first deficit zero/loss one, second deficit four

Scope: total deficit 24, main-path loss nine, no marked connectors, no long penalty, no rotors, no extra incidence slots, and a class-disjoint main path of fourteen A-chains joined by thirteen length-three corridors. Reversal puts the lesser endpoint deficit first, so the canonical first deficit is at most 12. This certificate covers canonical first deficit 0 with first loss 1 and second deficit 4, without additional restrictions on second loss or later chains.

Use the same pinned full bank as C457 and the same exact remaining-budget enumeration, now at depth 13. The depth-cap argument 78 does not change the physical budget 96. Thirteen joins use 78 of those units, leaving 18 ordinary rings. Each ring contributes at most five classes outside the path because it must intersect it. In this exact deficit/loss slice the path mask has 630 classes; the independent checker verifies this for every emitted mask. Union coverage lets every ring intersecting the mask in at most one class contribute, which is a relaxation.

The completed enumeration and both ordinary-ring union checks exclude this slice. [C813](../C813-unmarked-thirteen-join-first-0-loss-2-second-through-fourth-flat/STATEMENT.md) closes first loss 2 and links the preceding exclusions. [C814](../C814-unmarked-thirteen-join-first-0-loss-1-second-5-plus/STATEMENT.md) excludes second deficits 5 and higher. At first loss 1 only second deficits 0–3 remain. First loss 0 is not addressed here. The unrestricted range remains 5,901–5,905 plays.

From this directory in a full checkout, run `sha256sum -c SHA256SUMS && bash verify.sh` with Bash, Node.js, Python 3 and a C++20 compiler.
