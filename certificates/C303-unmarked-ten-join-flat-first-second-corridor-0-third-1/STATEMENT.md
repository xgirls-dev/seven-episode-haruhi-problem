# C303: Third deficit 1 after two flat chains

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The open path has loss nine, eleven A-chains and exactly ten length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first and second chains have zero deficit and zero loss, the first corridor is 0 in normalized labels, and the third chain has deficit 1. Its loss, the second corridor and all subsequent choices are unrestricted within the total budgets.

This replay retains the full bank, canonical path search, exact-count budget pruning and cycle catalogue from [C302](../C302-unmarked-ten-join-flat-first-second-corridor-0-third-2-loss-0/STATEMENT.md), changing only the third-chain filter to deficit 1 without a loss restriction. The bank's parity filter is valid because the total deficit is even and each odd-deficit chain has loss at least two: another odd-deficit chain is needed, leaving at most seven loss for either.

The replay finds 46 distinct masks. Each has 540 of the 720 rotation classes, and the completion budget is 36 ordinary rings. Both the native and independent Python coverage checks find that for every mask, the union with all ordinary rings that meet it in at most one class still misses a class. Thus no completion exists in this slice.

[C278](../C278-flat-prefix-continuation-equivalence/STATEMENT.md) transfers the exclusion to first corridor 6 when both initial chains are flat. Together with C302 and its predecessors, third deficits 1–24 are excluded for these two initial prefixes in this ten-join scope. Third deficit zero remains, and the unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` here from a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
