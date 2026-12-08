# C361: First deficit 2 and loss zero, flat second chain, first corridor 6

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first chain has deficit 2 and loss zero, the second has zero deficit and loss, and the first corridor has index 6 in the pinned enumerator. All later choices in this scope are included.

The replay uses the full chain bank and the same deterministic ticket rule as [C359](../C359-unmarked-eleven-join-first-2-loss-0-flat-second-corridor-0/STATEMENT.md). The eight batches are the eight residue classes modulo 8 of depth-four prefix tickets. In residue order, the distinct exact-depth class mask counts within batches are 45, 164, 159, 93, 41, 58, 119, 60. Counts need not be disjoint across batches. Every mask fails the necessary ordinary-ring coverage test, checked by both the native and Python implementations.

With [C360](../C360-deficit-two-flat-second-first-corridors/STATEMENT.md), C359 and C342–C358, this closes starting deficit 2. Earlier certificates close starting deficits 3–12, leaving only starting deficits 0 and 1 in this scoped unmarked eleven-join branch. The unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. The eight batches were tested separately. A sequential replay may take about 13 minutes. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
