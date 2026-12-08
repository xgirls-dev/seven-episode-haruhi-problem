# C419: Flat first chain, first corridors 0 or 6, flat second chain, third deficit two and loss zero

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. First deficit and loss are zero, forcing the first word `55555`. The first corridor is 0 or 6 and the second chain has deficit and loss zero, and the third has deficit two and loss zero. Later choices and budgets are unrestricted within the scope.

The replay rechecks [C305](../C305-flat-start-corridor-symmetry/STATEMENT.md) by comparing the exact class set of the first chain after normalizing the second head for each corridor. Corridors 0 and 6 give the same normalized state, so every continuation and ordinary-ring completion in one is relabeling-equivalent to one in the other. It suffices to enumerate corridor 0. The full bank and exact-count pruning yield 142 distinct exact masks across four shards. Every candidate mask misses a required class when combined with all ordinary rings overlapping the path in at most one class. Python independently checks the same coverage condition.

Together with [C418](../C418-unmarked-eleven-join-flat-first-corridors-0-6-flat-second-third-2-loss-1/STATEMENT.md) and its predecessors, this excludes third deficit two entirely here. Only third deficits zero or one remain after two flat chains in corridors 0 and 6. Other inequivalent corridors are not addressed. The unrestricted minimum remains between 5,901 and 5,905 plays.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
