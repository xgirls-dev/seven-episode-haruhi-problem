# C325: No unmarked eleven-join path with canonical first deficit 8–12

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. Orient by reversal so the first chain's deficit is at most the last's. This slice covers all first-chain deficits from 8 through 12, with no other prefix restriction. Values above 12 are impossible in this orientation because the first and last chains are distinct positions and their deficits sum to at most 24.

The replay uses the full direct and split chain bank from [C324](../C324-unmarked-ten-join-flat-start-corridor-3-second-0-1/STATEMENT.md), with exact-count deficit and loss pruning. It searches up to eleven joins and selects only depth eleven from the union of all four shards. No exact eleven-join path survives in this slice. The subset of shorter paths or profiles emitted during the search is not evidence for a completion. The ordinary-ring checks therefore receive an empty path set; they do not account for the exclusion.

The remaining first deficits in the unmarked eleven-join case are 0–7. The unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
