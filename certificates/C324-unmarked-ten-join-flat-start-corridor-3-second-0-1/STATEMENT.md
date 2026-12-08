# C324: Closing the unmarked ten-join branch at deficit 24

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, eleven A-chains and exactly ten length-three joins. Orient by reversal so the first chain's deficit is at most the last's. In this final slice the first chain is flat (zero deficit and loss), the first corridor is 3, and the second chain has deficit 0 or 1. The rest of the path is unrestricted within the scope.

The replay uses the complete chain bank, canonical class-disjoint enumeration and exact-count budget pruning from [C323](../C323-unmarked-ten-join-flat-start-corridor-3-second-2/STATEMENT.md). The four shards yield 224 distinct depth-ten masks, each with 540 of the 720 rotation classes. The remaining budget is 36 ordinary rings. Both native and independent Python checks show that, for each mask, even the union of all rings meeting the path in at most one class misses a required class. [C305](../C305-flat-start-corridor-symmetry/STATEMENT.md) transfers the exclusion to corridor 4.

## Why the branch is complete

The orientation bounds the first deficit by 12. C214 through C259 cover its positive values. For first deficit zero the checked bank has losses from zero through four. C260 through [C279](../C279-flat-second-chain-corridor-transfer/STATEMENT.md) cover positive loss. For a flat first chain, C265 excludes corridors 1 and 7, [C315](../C315-no-exit-after-four-flat-chains/STATEMENT.md) and its prerequisites close 0 and 6, and [C316](../C316-unmarked-ten-join-flat-start-corridor-2-closed/STATEMENT.md) closes 2 and 5. C317 through C323 exclude second deficits 2–24 in the last corridor pair, 3 and 4. This certificate excludes the two remaining second deficits.

This closes exactly the scoped unmarked, zero-long-penalty, zero-rotor, no-extra-incidence ten-join branch. Eleven or more joins in this family and other outstanding families still need analysis. The unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
