# C353: First deficit 2 and loss 1, flat second chain, first corridors 4–7

Scope: total deficit 24, no marked connectors, no long penalty, no rotors and no extra incidence slots. The main path has loss nine, twelve A-chains and exactly eleven length-three joins. Orient by reversal so the first chain's deficit is at most the last's. The first chain has deficit 2 and loss 1, and the second has zero deficit and loss. The first corridor uses an index from 4 through 7 in the pinned enumerator's zero-based ordering. All later choices in this scope are included.

The replay uses the full bank, exact-count budget pruning and canonical class-disjoint enumeration. Its four shards yield 181 distinct exact eleven-join class masks, with the same sorted mask file as [C352](../C352-unmarked-eleven-join-first-2-loss-1-flat-second-corridors-0-3/STATEMENT.md). No corridor symmetry is assumed. With no extra incidence slots, every complementary ordinary ring can overlap the path in at most one class. For every mask, the path and all rings satisfying this necessary condition miss a required class. The Python check independently repeats the coverage test, not the path enumeration.

Together with C349 through C352, this closes first loss 1 at first deficit 2. With C342 through C348, only first loss zero remains at first deficit 2. First deficits 0–1 remain separate. The unrestricted bound is unchanged.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
