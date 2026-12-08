# C375: First deficit zero and loss two, second deficit zero and positive loss

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first chain has deficit zero and loss two, so the loss formula forces two A steps and the run word is `555`. The second chain has deficit zero and positive loss. All corridor choices and subsequent budgets within the scope are included.

The replay uses the full bank and exact count pruning from [C374](../C374-unmarked-eleven-join-first-0-loss-2-second-1-2/STATEMENT.md). The union of all four shards contains eight distinct exact eleven-join class masks. With no extra incidence slots, each complementary ordinary ring can overlap the path in at most one class. For each mask, the path and the union of all such eligible rings miss a required class. Python independently checks ring coverage on the generated masks, not the path enumeration.

At first loss two, only a flat second chain (zero deficit and loss) remains open. Starting losses zero and one are also open in this branch. The unrestricted minimum remains between 5,901 and 5,905 plays.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
