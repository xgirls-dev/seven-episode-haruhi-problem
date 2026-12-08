# C317: Second deficits 19–24 after a flat start in corridor 3

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, eleven A-chains and exactly ten length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first chain is flat (zero deficit and loss), the first corridor is 3, and the second chain has deficit 19–24. All other choices are unrestricted within the total budgets.

The replay regenerates the full direct and split chain bank through deficit 24, with an overlap audit at 19, and uses the class-disjoint search and exact-count budget test from [C316](../C316-unmarked-ten-join-flat-start-corridor-2-closed/STATEMENT.md). The only change to the native search predicate is the first corridor and second deficit range. Four exhaustive shards emit no exact ten-join paths; shorter partial profiles in the same run are not counted. A ring-completion argument is therefore unnecessary in this slice.

[C305](../C305-flat-start-corridor-symmetry/STATEMENT.md) identifies corridor 3 with corridor 4 up to relabeling before the second chain. Thus this exclusion covers both. Second deficits 0–18 in that representative remain, apart from prior prefix obstructions. The unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
