# C772: Thirteen unmarked joins, first deficit one and loss at least five

Scope: total deficit 24, main-path loss nine, no marked connectors, no long penalty, no rotors, no extra incidence slots, and a class-disjoint main path of fourteen A-chains joined by thirteen length-three corridors. Reversal puts the lesser endpoint deficit first, so the canonical first deficit is at most 12. This certificate covers canonical first deficit 1 and first loss at least 5, without restrictions on later chains beyond the stated scope.

Use the same pinned full bank as C457 and the same exact remaining-budget enumeration, now at depth 13. The depth-cap argument 78 does not change the physical budget 96. Thirteen joins use 78 of those units, leaving 18 ordinary rings. Each ring contributes at most five classes outside the path because it must intersect it. In this exact deficit/loss slice the path mask has 630 classes; the independent checker verifies this for every emitted mask. Union coverage lets every ring intersecting the mask in at most one class contribute, which is a relaxation.

The completed enumeration and both ordinary-ring union checks exclude this slice. The full bank excludes first loss below 2 at odd deficit; [C771](../C771-unmarked-thirteen-join-first-2-loss-0-second-through-fourth-flat/STATEMENT.md) completes the exclusion of first deficit 2 in the thirteen-join scope. This result does not address first deficit 0 or first deficit 1 with losses 2 through 4. The unrestricted range remains 5,901–5,905 plays.

From this directory in a full checkout, run `sha256sum -c SHA256SUMS && bash verify.sh` with Bash, Node.js, Python 3 and a C++20 compiler.
