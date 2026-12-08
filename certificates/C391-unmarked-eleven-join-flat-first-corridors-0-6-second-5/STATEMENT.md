# C391: Flat first chain, first corridors 0 or 6, second deficit five

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. First deficit and loss are zero, forcing the first word `55555`. The first corridor is 0 or 6 and the second chain has deficit five. Later choices and budgets are unrestricted within the scope.

The replay rechecks [C305](../C305-flat-start-corridor-symmetry/STATEMENT.md) by comparing the exact class set of the first chain after normalizing the second head for each corridor. Corridors 0 and 6 give the same normalized state, so every continuation and ordinary-ring completion in one is relabeling-equivalent to one in the other. It suffices to enumerate corridor 0. The full bank and exact-count pruning yield 248 distinct exact masks across four shards. Every mask misses a required class even after adding all rings that overlap the path in at most one class, as the no-extra-incidence condition requires. Python checks this final union independently.

Together with [C389](../C389-unmarked-eleven-join-flat-first-corridors-0-6-second-8-plus/STATEMENT.md) and [C390](../C390-unmarked-eleven-join-flat-first-corridors-0-6-second-6-7/STATEMENT.md), this leaves second deficits zero through four open for corridors 0 and 6. The other inequivalent corridors are not addressed here. The unrestricted minimum remains between 5,901 and 5,905 plays.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
