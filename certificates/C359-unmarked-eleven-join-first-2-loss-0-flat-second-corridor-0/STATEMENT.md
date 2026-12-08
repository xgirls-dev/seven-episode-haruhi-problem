# C359: First deficit 2 and loss zero, flat second chain, first corridor 0

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first chain has deficit 2 and loss zero, the second has zero deficit and loss, and the first corridor has index 0 in the pinned enumerator. All later choices in this scope are included.

The replay uses the full bank, exact-count pruning and canonical class-disjoint enumeration from [C358](../C358-unmarked-eleven-join-first-2-loss-0-second-0-positive-loss/STATEMENT.md). At depth four, each canonical prefix receives a deterministic ticket before any modulo filter is applied. The batches test residues 0, 1 and 3 modulo 4 and residues 2 and 6 modulo 8. These partition the eight residues modulo 8. Worker count does not alter the ticket order.

The batches yield respectively 92, 218, 162, 119 and 161 distinct exact-depth masks within each batch (in replay order 0 mod 4, 1 mod 4, 2 mod 8, 6 mod 8, 3 mod 4). Counts may overlap across batches. Every mask fails the necessary coverage test: the path and all ordinary rings that overlap it in at most one class still miss a required class. The Python checker independently repeats the ring-union test, not the path enumeration.

Only first corridor 0 is ruled out by this certificate. The unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` in this directory in a full checkout. The sequential replay can take around 12 minutes. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
