# C369: First deficit 1 and loss 2, followed by a flat chain

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first chain has deficit 1 and loss 2; the second has deficit and loss zero.

[C368](../C368-deficit-one-flat-second-prefix-states/STATEMENT.md) found four viable prefixes, equivalent in pairs by relabeling. This replay does not rely on that reduction. It includes all first corridor choices and all later budgets, using the full bank and exact count pruning from [C367](../C367-unmarked-eleven-join-first-1-loss-2-second-0-positive-loss/STATEMENT.md). The union of all four shards contains 240 distinct exact eleven-join class masks. With no extra incidence slots, each complementary ordinary ring can overlap the path in at most one class. For each mask, the path and the union of all such eligible rings miss a required class. Python independently checks the ring coverage on the generated masks, not the path enumeration.

Together with the previous slices, this rules out starting deficit 1 in the stated eleven-join scope. Starting deficit zero remains open. The unrestricted minimum remains between 5,901 and 5,905 plays.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
