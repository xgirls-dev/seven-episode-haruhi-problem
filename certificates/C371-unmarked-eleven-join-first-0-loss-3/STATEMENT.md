# C371: First deficit zero and loss three

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first chain has deficit zero and loss three, so the loss formula forces one A step and the run word is `55`. The second and subsequent chains are unrestricted within the scope.

The replay uses the full bank and exact count pruning from [C370](../C370-unmarked-eleven-join-first-0-loss-4/STATEMENT.md). The union of all four shards contains 186 distinct exact eleven-join class masks. With no extra incidence slots, each complementary ordinary ring can overlap the path in at most one class. For each mask, the path and the union of all such eligible rings miss a required class. Python independently checks ring coverage on the generated masks, not the path enumeration.

Starting deficit zero with first loss zero through two remains open in this branch. The unrestricted minimum remains between 5,901 and 5,905 plays.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
