# C320: Second deficits 6–9 after a flat start in corridor 3

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, eleven A-chains and exactly ten length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first chain is flat (zero deficit and loss), the first corridor is 3, and the second chain has deficit 6–9. All other choices are unrestricted within the total budgets.

The replay uses the chain bank, canonical class-disjoint search and exact-count budget pruning from [C317](../C317-unmarked-ten-join-flat-start-corridor-3-second-19-24/STATEMENT.md), with the second-deficit filter changed to 6–9. The four shards yield 112 distinct depth-ten path masks, each with 540 of the 720 rotation classes. The remaining budget is 36 ordinary rings. Both the native and Python checks show that for every mask, even the union of all ordinary rings meeting the path in at most one class misses a required class. No completion exists in this slice.

[C305](../C305-flat-start-corridor-symmetry/STATEMENT.md) transfers this exclusion to corridor 4. Together with [C319](../C319-unmarked-ten-join-flat-start-corridor-3-second-10-13/STATEMENT.md) and its predecessors, this leaves only second deficits 0–5 in the remaining first-corridor representative, subject to earlier prefix obstructions. The unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
