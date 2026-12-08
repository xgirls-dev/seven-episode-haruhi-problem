# C383: First deficit zero and loss one, second deficit two

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first chain has deficit zero and loss one, so the loss formula forces three A steps and the run word is `5555`. The second chain has deficit two. All corridor choices and subsequent budgets within the scope are included.

The replay uses the full bank and exact count pruning from [C382](../C382-unmarked-eleven-join-first-0-loss-1-second-1/STATEMENT.md). The four deterministic prefix-ticket residues modulo four give 65, 76, 137, 134 distinct exact masks respectively, deduplicated within each residue. The replay queries one residue at a time so each has its own time limit. Equal masks in different residues do not affect coverage. With no extra incidence slots, each complementary ordinary ring can overlap the path in at most one class. For each mask, the path and the union of all such eligible rings miss a required class. Python independently checks ring coverage on the generated masks, not the path enumeration.

At first loss one, only second deficit zero remains. First loss zero also remains open. The unrestricted minimum remains between 5,901 and 5,905 plays.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
