# C362: First deficit 1, first losses 5–7

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first chain has deficit 1 and loss at least 5. The bank caps odd-deficit losses at 7. All corridor choices and later chain budgets in this scope are included.

The replay uses the full chain bank, exact-count budget pruning and class-disjoint enumeration as in [C361](../C361-unmarked-eleven-join-first-2-loss-0-flat-second-corridor-6/STATEMENT.md). The union of all four shards contains no exact eleven-join mask. Shorter profiles do not count, and no ring-completion argument is needed.

The bank check excludes loss 0 or 1 at odd deficit, so first deficit 1 now has only first losses 2–4 open in this branch. First deficit zero remains separate. The unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
