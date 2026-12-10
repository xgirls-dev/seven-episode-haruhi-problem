# C685: Thirteen unmarked joins, canonical first deficits six and seven

Scope: total deficit 24, main-path loss nine, no marked connectors, no long penalty, no rotors, no extra incidence slots, and a class-disjoint main path of fourteen A-chains joined by thirteen length-three corridors. Reversal puts the lesser endpoint deficit first, so the canonical first deficit is at most 12. This certificate covers first deficits 6–7 at all losses, without further restrictions on the subsequent chains.

Use the same pinned full bank as C457 and the same exact remaining-budget enumeration, now at depth 13. The depth-cap argument 78 does not change the physical budget 96. Thirteen joins use 78 of those units, leaving 18 ordinary rings. Each ring contributes at most five classes outside the path because it must intersect it. In this exact deficit/loss slice the path mask has 630 classes; the independent checker verifies this for every emitted mask. Union coverage lets every ring intersecting the mask in at most one class contribute, which is a relaxation.

All four shards finish with no class-disjoint exact-budget mask at exactly thirteen joins. [C684](../C684-unmarked-thirteen-join-first-8-12/STATEMENT.md) excludes first deficits 8–12. First deficits 0–5 remain open at thirteen joins in this scope. C683 addresses exactly twelve joins, not this case. The unrestricted range remains 5,901–5,905 plays.

From this directory in a full checkout, run `sha256sum -c SHA256SUMS && bash verify.sh` with Bash, Node.js, Python 3 and a C++20 compiler.
