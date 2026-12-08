# C338: First deficit 3, first losses 3–7

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first chain has deficit 3 and loss at least 3. The chain bank caps odd-deficit losses at 7. The second chain and all later choices are unrestricted within this scope.

The replay uses the full bank, exact-count budget pruning and canonical class-disjoint enumeration from [C337](../C337-unmarked-eleven-join-first-4-loss-0-flat-second/STATEMENT.md). The union of all four shards contains 72 distinct exact eleven-join class masks. With no extra incidence slots, each complementary ordinary ring can overlap the path in at most one class. For every mask, the path and all rings meeting this necessary condition still miss a required class. The Python check repeats the coverage test independently; it does not independently enumerate paths.

The bank check excludes loss 0 or 1 at odd deficit, so first deficit 3 can now only occur at first loss 2 in this branch. First deficits 0–2 remain separate. The unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
